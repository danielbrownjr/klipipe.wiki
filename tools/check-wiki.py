#!/usr/bin/env python3
"""Check this wiki's Markdown page links, code fences, and Bash examples."""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE_NAME = re.compile(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*")
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^\s)]+)\)")
HEADING = re.compile(r"^#{1,6} (.+)$")
FENCE = re.compile(r"^(`{3,})(\w*)\s*$")


def inspect_page(path, errors):
    """Collect headings and links outside code fences."""
    anchors = set()
    links = []
    bash_count = 0
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        marker = FENCE.fullmatch(line)
        if fence is not None:
            if marker and len(marker[1]) >= fence[0] and not marker[2]:
                if fence[1] == "bash":
                    bash_count += 1
                    check = subprocess.run(
                        ["bash", "--noprofile", "--norc", "-n"],
                        input="\n".join(fence[3]) + "\n",
                        text=True,
                        capture_output=True,
                        env={"PATH": "/usr/bin:/bin"},
                    )
                    if check.returncode:
                        errors.append(f"{path.name}:{fence[2]}: {check.stderr.strip()}")
                fence = None
            else:
                fence[3].append(line)
            continue
        if marker:
            fence = (len(marker[1]), marker[2], number, [])
            continue
        heading = HEADING.match(line)
        if heading:
            slug = re.sub(r"[^\w -]", "", heading[1].lower()).replace(" ", "-")
            anchor = slug
            suffix = 1
            while anchor in anchors:
                anchor = f"{slug}-{suffix}"
                suffix += 1
            anchors.add(anchor)
        links.extend((number, match[1]) for match in LINK.finditer(line))
    if fence is not None:
        errors.append(f"{path.name}:{fence[2]}: unclosed code fence")
    return anchors, links, bash_count


def main():
    errors = []
    pages = {}
    links = {}
    bash_count = 0
    for path in sorted(ROOT.glob("*.md")):
        name = path.stem
        if name not in {"_Sidebar", "_Footer"} and not PAGE_NAME.fullmatch(name):
            errors.append(f"{path.name}: invalid page name")
        pages[name], links[name], count = inspect_page(path, errors)
        bash_count += count

    content = pages.keys() - {"_Sidebar", "_Footer"}
    sidebar = set()
    internal = 0
    external = set()
    for source, destinations in links.items():
        for line, destination in destinations:
            if destination.startswith(("https://", "http://")):
                external.add(destination)
                continue
            internal += 1
            target, _, anchor = destination.removeprefix("./").partition("#")
            target = target or source
            if target not in content or (anchor and anchor not in pages[target]):
                errors.append(f"{source}.md:{line}: unresolved wiki link {destination}")
            if source == "_Sidebar":
                sidebar.add(target)

    for page in sorted(content - sidebar):
        errors.append(f"{page}.md: missing from _Sidebar.md")
    if errors:
        print("\n".join(errors))
        return 1
    print(
        f"{len(content)} pages, {len(pages) - len(content)} navigation files, "
        f"{internal} internal links, {len(external)} external URLs, "
        f"{bash_count} Bash blocks checked"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
