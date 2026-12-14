"""Refresh the ?v=<hash> suffix on every logo and tool icon in README.md.

GitHub tells browsers to cache repo images for 5 minutes, so a changed image keeps the
old look until the URL changes. The suffix is the first 8 characters of the file's SHA-1,
so it only changes when the image does.

Usage:  python3 scripts/bust_cache.py   (run from the repo root)
"""
import hashlib
import re

README = "README.md"


def stamp(m):
    path = m.group(1)
    digest = hashlib.sha1(open(path, "rb").read()).hexdigest()[:8]
    return f'src="{path}?v={digest}"'


text = open(README).read()
text = re.sub(r'src="(assets/(?:tools|logos)/[a-z_]+\.png)(?:\?v=[0-9a-f]+)?"', stamp, text)
open(README, "w").write(text)
print("README.md image hashes refreshed")
