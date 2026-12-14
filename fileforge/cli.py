#!/usr/bin/env python3
"""
ELM369 Termux FileForge v0.1.0 - Command Line Interface
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import FileForge, VERSION, PROJECT_ID, ANCHOR, FileForgeError, SafetyError, IntegrityError


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="fileforge",
        description=f"{PROJECT_ID} v{VERSION} — additive file & project builder for Termux",
    )
    parser.add_argument(
        "--workspace", "-w",
        default=".",
        help="Workspace directory (default: current directory)",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")

    sub = parser.add_subparsers(dest="command", required=True)

    # status
    sub.add_parser("status", help="Show tool status and workspace info")

    # create
    p_create = sub.add_parser("create", help="Create a single file")
    p_create.add_argument("path", help="Relative path of the new file")
    p_create.add_argument("--content", "-c", default="", help="File content")
    p_create.add_argument("--file", "-f", help="Read content from an existing file")
    p_create.add_argument("--overwrite", action="store_true", help="Allow overwrite (default: refuse)")
    p_create.add_argument("--template", "-t", help="Template name from templates/")
    p_create.add_argument("--var", action="append", default=[], help="Template variable KEY=VALUE")

    # project
    p_proj = sub.add_parser("project", help="Build a project from a JSON manifest")
    p_proj.add_argument("manifest", help="Path to manifest JSON")
    p_proj.add_argument("--overwrite", action="store_true")

    # zip
    p_zip = sub.add_parser("zip", help="Package a directory into a ZIP")
    p_zip.add_argument("source", help="Source directory (relative to workspace)")
    p_zip.add_argument("--name", help="Output ZIP name")
    p_zip.add_argument("--no-checksums", action="store_true", help="Skip embedding checksum manifest")

    # verify
    p_ver = sub.add_parser("verify", help="Verify a file against expected SHA-256")
    p_ver.add_argument("path", help="Relative path")
    p_ver.add_argument("sha256", help="Expected SHA-256 hex digest")

    # list-builds
    sub.add_parser("list-builds", help="List recorded builds")

    args = parser.parse_args(argv)

    try:
        ff = FileForge(workspace=args.workspace)

        if args.command == "status":
            print(json.dumps(ff.status(), indent=2))
            return 0

        if args.command == "create":
            content = args.content
            if args.file:
                content = Path(args.file).read_text(encoding="utf-8")
            variables = {}
            for item in args.var:
                if "=" in item:
                    k, v = item.split("=", 1)
                    variables[k] = v
            info = ff.create_file(
                args.path,
                content=content,
                overwrite=args.overwrite,
                template=args.template,
                variables=variables if variables else None,
            )
            print(json.dumps(info, indent=2))
            return 0

        if args.command == "project":
            manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
            info = ff.build_project(manifest, overwrite=args.overwrite)
            print(json.dumps(info, indent=2))
            return 0

        if args.command == "zip":
            info = ff.make_zip(
                args.source,
                zip_name=args.name,
                include_checksums=not args.no_checksums,
            )
            print(json.dumps(info, indent=2))
            return 0

        if args.command == "verify":
            ok = ff.verify(args.path, args.sha256)
            print(json.dumps({"path": args.path, "ok": ok}, indent=2))
            return 0

        if args.command == "list-builds":
            builds = ff.manager.list_builds()
            print(json.dumps(builds, indent=2))
            return 0

    except SafetyError as e:
        print(f"[SAFETY] {e}", file=sys.stderr)
        return 2
    except IntegrityError as e:
        print(f"[INTEGRITY] {e}", file=sys.stderr)
        return 3
    except FileForgeError as e:
        print(f"[ERROR] {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"[UNEXPECTED] {type(e).__name__}: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
