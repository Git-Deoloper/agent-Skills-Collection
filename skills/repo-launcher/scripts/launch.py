#!/usr/bin/env python3
"""A limited repo readiness check and explicit, authenticated gh creation helper."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys

OWNER = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?\Z")
NAME = re.compile(r"[A-Za-z0-9_.-]{1,100}\Z")
SKIP = {".git", "node_modules", ".venv", "venv", "__pycache__", ".pytest_cache", "dist", "build"}
SECRET_NAMES = {".env", "credentials.json", "secrets.json", "id_rsa", "id_ed25519", ".npmrc"}
SECRET_SUFFIX = {".pem", ".key", ".p12", ".pfx"}


def validate_target(target):
    parts = target.split("/")
    if len(parts) != 2 or not OWNER.fullmatch(parts[0]) or not NAME.fullmatch(parts[1]) or parts[1] in {".", ".."} or parts[1].startswith("-"):
        raise ValueError("Use a valid GitHub personal OWNER/REPO name.")
    return parts[0], parts[1]


def creation_command(target, visibility, description):
    validate_target(target)
    if visibility not in {"public", "private"}:
        raise ValueError("Choose public or private explicitly.")
    if not description.strip() or len(description) > 350 or any(ord(c) < 32 for c in description):
        raise ValueError("Provide a single-line description of 1-350 characters.")
    return ["gh", "repo", "create", target, "--" + visibility, "--description", description, "--add-readme"]


def run_gh(args):
    env = dict(os.environ, GH_HOST="github.com", GH_PROMPT_DISABLED="1")
    return subprocess.run(args, env=env, capture_output=True, text=True, timeout=45, check=False)


def create(target, visibility, description, apply=False, runner=run_gh, which=shutil.which):
    owner, _ = validate_target(target)
    cmd = creation_command(target, visibility, description)
    if not apply:
        return 0, {"status": "preview", "command": shlex.join(cmd), "manual_url": "https://github.com/new", "target": target, "visibility": visibility}
    if not which("gh"):
        return 2, {"status": "blocked", "reason": "GitHub CLI is not installed; use an authorized connector or the GitHub new-repository page.", "manual_url": "https://github.com/new"}
    try:
        identity = runner(["gh", "api", "--hostname", "github.com", "user", "--jq", ".login"])
        if identity.returncode or identity.stdout.strip().lower() != owner.lower():
            return 2, {"status": "blocked", "reason": "Authenticated personal account could not be verified as the requested owner. Sign in securely to that account."}
        outcome = runner(cmd)
        if outcome.returncode:
            return 2, {"status": "unverified", "reason": "Creation did not return success. Inspect the target repository before retrying; it might already exist."}
        verified = runner(["gh", "repo", "view", target, "--json", "nameWithOwner,visibility,url,defaultBranchRef"])
        try:
            metadata = json.loads(verified.stdout) if not verified.returncode else {}
        except (ValueError, TypeError):
            metadata = {}
        if (metadata.get("nameWithOwner", "").lower() == target.lower() and metadata.get("visibility", "").lower() == visibility and metadata.get("url", "").lower().rstrip("/") == ("https://github.com/" + target).lower()):
            return 0, {"status": "created", "repository": metadata}
        return 2, {"status": "unverified", "reason": "Creation returned success but metadata verification did not. Inspect before retrying."}
    except (OSError, subprocess.TimeoutExpired):
        return 2, {"status": "unverified", "reason": "GitHub CLI failed or timed out. Inspect the target before retrying."}


def check(root):
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Choose a real project directory.")
    required = ["README.md", "LICENSE", ".gitignore", "CONTRIBUTING.md"]
    missing = [p for p in required if not (root / p).is_file() or (root / p).is_symlink() or not (root / p).stat().st_size]
    wf = root / ".github" / "workflows"
    if not any(p.is_file() and not p.is_symlink() and p.stat().st_size for pat in ("*.yml", "*.yaml") for p in wf.glob(pat)):
        missing.append(".github/workflows/*.yml")
    risks = []
    for directory, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not (Path(directory) / d).is_symlink())
        for name in sorted(files):
            p = Path(directory) / name
            low = name.lower()
            if p.is_symlink() or low in SECRET_NAMES or (low.startswith(".env.") and low not in {".env.example", ".env.sample", ".env.template"}) or p.suffix.lower() in SECRET_SUFFIX:
                risks.append(p.relative_to(root).as_posix())
    return {"status": "needs-review" if missing or risks else "basic-check-passed", "missing": missing, "review_paths": sorted(risks), "limitation": "Checks selected files and risky filenames only; does not inspect contents, Git history, dependencies, or prove absence of secrets."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    c = sub.add_parser("create", help="Preview or explicitly create an initialized remote repository")
    c.add_argument("target"); c.add_argument("--visibility", required=True, choices=["public", "private"])
    c.add_argument("--description", required=True); c.add_argument("--apply", action="store_true")
    k = sub.add_parser("check", help="Check basic local repository readiness"); k.add_argument("directory")
    args = parser.parse_args(argv)
    try:
        if args.action == "create":
            code, report = create(args.target, args.visibility, args.description, args.apply)
        else:
            report = check(args.directory); code = 0 if report["status"] == "basic-check-passed" else 2
        print(json.dumps(report, indent=2)); return code
    except ValueError as exc:
        print(str(exc), file=sys.stderr); return 2

if __name__ == "__main__":
    raise SystemExit(main())
