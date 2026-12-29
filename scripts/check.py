#!/usr/bin/env python3
"""Check marketplace.toml: install every Plugin from its public address, start it, ask for its health.

Usage: python3 -I scripts/check.py    (CRUSTCOMP_BIN: the crustcomp to use, default: from PATH)
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent / "marketplace.toml"
ARCHIVE = r"https://github\.com/[\w.-]+/[\w.-]+/releases/download/v{version}/{name}-{version}\.tar\.zst"


def problems(catalog):
    """What can be seen without a download."""
    found = []
    names = [p["name"] for p in catalog.get("plugins", [])]
    found += [f"{name}: listed more than once" for name in sorted(set(names)) if names.count(name) > 1]
    for p in catalog.get("plugins", []):
        pattern = ARCHIVE.format(name=re.escape(p["name"]), version=re.escape(p["version"]))
        if not re.fullmatch(pattern, p["archive"]):
            found.append(f"{p['name']}: archive must be the {p['name']}-{p['version']}.tar.zst of the GitHub release v{p['version']}")
        found += [f"{p['name']}: dependency {d} is not listed" for d in p.get("dependencies", []) if d not in names]
    for bundle, members in catalog.get("bundles", {}).items():
        found += [f"bundle {bundle}: {m} is not listed" for m in members if m not in names]
    return found


def install_order(plugins):
    """Dependencies first."""
    done, left = [], list(plugins)
    while left:
        ready = [p for p in left if set(p.get("dependencies", [])) <= {d["name"] for d in done}]
        if not ready:
            sys.exit("dependencies form a circle: " + ", ".join(p["name"] for p in left))
        done += ready
        left = [p for p in left if p not in ready]
    return done


def main():
    catalog = tomllib.loads(CATALOG.read_text())
    if found := problems(catalog):
        sys.exit("\n".join(found))
    plugins = install_order(catalog.get("plugins", []))
    if not plugins:
        print("ok: the catalog is empty")
        return
    binary = os.environ.get("CRUSTCOMP_BIN", "crustcomp")
    # Under /tmp: a longer path does not fit into the address of a Unix socket.
    with tempfile.TemporaryDirectory(prefix="cat-", dir="/tmp") as tmp:
        root = Path(tmp, "root")
        source = Path(tmp, "catalog")
        source.mkdir()
        shutil.copy(CATALOG, source)

        def crustcomp(*args, **kwargs):
            print("+ crustcomp", *args, flush=True)
            return subprocess.run([binary, "--root", str(root), *args], check=True, text=True, **kwargs)

        crustcomp("init")
        crustcomp("marketplace", "add", "check", str(source))
        for p in plugins:
            # Checks the SHA-256, and the entry against the plugin.toml in the archive.
            crustcomp("plugin", "install", f"{p['name']}@check")
            for text in ("LICENSE", "THIRD-PARTY-LICENSES.txt"):
                file = root / "plugins" / p["name"] / text
                if not file.is_file() or not file.stat().st_size:
                    sys.exit(f"{p['name']}: the archive has no {text}")
        names = [p["name"] for p in plugins]
        crustcomp("enable", *names)
        try:
            crustcomp("start")
            deadline = time.monotonic() + 60
            while True:
                status = json.loads(crustcomp("status", "--json", stdout=subprocess.PIPE).stdout)
                healthy = {p["name"] for p in status["plugins"] if p["healthy"] and p["restart_count"] == 0}
                if healthy >= set(names):
                    break
                if time.monotonic() > deadline:
                    for name in sorted(set(names) - healthy):
                        crustcomp("logs", name, "--lines", "30")
                    sys.exit("not healthy: " + ", ".join(sorted(set(names) - healthy)))
                time.sleep(2)
        finally:
            crustcomp("stop")
    print("ok:", ", ".join(f"{p['name']} {p['version']}" for p in plugins))


if __name__ == "__main__":
    main()
