"""Check a proposed profile without fetching any feed or executing its contents."""

import hashlib
from pathlib import Path
import re
import subprocess
import sys

START = "<!-- BLOG-POST-LIST:START -->"
END = "<!-- BLOG-POST-LIST:END -->"
POST = re.compile(
    r"\*\*\[([^\n]+)\]\((https://nineliveszerotrust\.com/blog/[a-z0-9-]+/)\)\*\*<br>\n"
    r"<sub>[A-Z][a-z]{2} \d{1,2}, \d{4}</sub>\n\n([^\n]+)"
)


def sections(data):
    text = data.decode("utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(END) < text.index(START):
        raise ValueError("expected one ordered marker pair")
    before, rest = text.split(START)
    feed, after = rest.split(END)
    return before, feed, after


def check(original, proposed, approved=None):
    if approved is not None and hashlib.sha256(proposed).hexdigest() != approved:
        raise ValueError("proposal digest changed")
    before, _, after = sections(original)
    left, posts, right = sections(proposed)
    if (before, after) != (left, right):
        raise ValueError("changes outside the feed markers")
    entries = posts.strip("\n").split("\n\n**[")
    if not 1 <= len(entries) <= 5:
        raise ValueError("unexpected number of posts")
    seen = set()
    for index, entry in enumerate(entries):
        match = POST.fullmatch(("**[" if index else "") + entry)
        if not match:
            raise ValueError("unexpected post format or URL")
        title, link, description = match.groups()
        if link in seen:
            raise ValueError("duplicate post")
        seen.add(link)
        for value in (title, description):
            if (not value.strip() or not value.isprintable()
                    or any(char in value for char in "<>[]*\\\x60")
                    or re.search(r"https?://|www\.", value, re.I)):
                raise ValueError("plain text title and description required")


if __name__ == "__main__":
    proposal = Path(sys.argv[1])
    if proposal.is_symlink() or not proposal.is_file():
        raise SystemExit("Expected a regular README file")
    base = subprocess.check_output(["git", "show", "HEAD:README.md"])
    check(base, proposal.read_bytes(), sys.argv[2] if len(sys.argv) == 3 else None)
