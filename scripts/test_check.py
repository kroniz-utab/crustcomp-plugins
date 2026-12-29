#!/usr/bin/env python3
"""The checks of check.py that need no download."""
import copy

import check

GOOD = {
    "plugins": [
        {"name": "b", "version": "1.0.0", "dependencies": ["a"],
         "archive": "https://github.com/o/r/releases/download/v1.0.0/b-1.0.0.tar.zst"},
        {"name": "a", "version": "0.2.0",
         "archive": "https://github.com/o/r/releases/download/v0.2.0/a-0.2.0.tar.zst"},
    ],
    "bundles": {"all": ["a", "b"]},
}


def broken(change):
    catalog = copy.deepcopy(GOOD)
    change(catalog)
    return check.problems(catalog)


assert check.problems(GOOD) == []
assert [p["name"] for p in check.install_order(GOOD["plugins"])] == ["a", "b"]
assert broken(lambda c: c["plugins"].append(c["plugins"][0]))
assert broken(lambda c: c["plugins"][0].update(version="1.0.1"))
assert broken(lambda c: c["plugins"][0].update(archive="https://example.com/b-1.0.0.tar.zst"))
assert broken(lambda c: c["plugins"][0].update(archive="http://github.com/o/r/releases/download/v1.0.0/b-1.0.0.tar.zst"))
assert broken(lambda c: c["plugins"][0].update(dependencies=["c"]))
assert broken(lambda c: c["bundles"].update(all=["c"]))
print("ok")
