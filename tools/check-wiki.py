#!/usr/bin/env python3
"""Check the supported Markdown subset used by the Klipipe wiki."""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE_NAME = re.compile(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*")
ANCHOR = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
HEADING = re.compile(r" {0,3}#{1,6}[ \t]+(.+)")
HEADING_TEXT = re.compile(r"[A-Za-z0-9 ,.-]+")
FENCE = re.compile(r"([ \t]*)(`{3,}|~{3,})(.*)")
CODE_DELIMITER = re.compile(r"(?<!\\)`+")
LINK = re.compile(r"\[\[([A-Za-z0-9-]+)\]\]|(?<!!)\[[^\[\]]+\]\(([^\s()<>\"']+)\)")
SHELLS = {
    "bash": ["bash", "--noprofile", "--norc", "-n"],
    "shell": ["bash", "--noprofile", "--norc", "-n"],
    "sh": ["sh", "-n"],
    "zsh": ["zsh", "-f", "-n"],
}
DISPLAY = {"text", "json"}
NAVIGATION = {"_Sidebar", "_Footer"}


def remove_inline_code(line):
    """Mask same-line code spans while preserving surrounding Markdown."""
    pieces = []
    end = 0
    while opening := CODE_DELIMITER.search(line, end):
        closing = re.search(
            rf"(?<!`)`{{{len(opening[0])}}}(?!`)", line[opening.end():]
        )
        if closing is None:
            raise ValueError("unmatched backticks; keep inline code on one line")
        pieces.extend((line[end:opening.start()], "CODE"))
        end = opening.end() + closing.end()
    return "".join(pieces) + line[end:]


def syntax_check(language, lines):
    try:
        result = subprocess.run(
            SHELLS[language],
            input="\n".join(lines) + "\n",
            text=True,
            capture_output=True,
            env={"PATH": "/usr/bin:/bin"},
        )
    except FileNotFoundError:
        return f"{language} syntax check needs {SHELLS[language][0]} on PATH"
    if result.returncode:
        return f"{language} syntax error: {result.stderr.strip()}"
    return None


def inspect_page(path, errors):
    anchors = set()
    links = []
    shell_count = 0
    fence = None
    previous = ""
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        location = f"{path.name}:{number}"
        marker = FENCE.fullmatch(line)
        if fence is not None:
            indent, delimiter, language, start, body = fence
            if (marker and len(marker[1]) <= 3 and "\t" not in marker[1]
                    and marker[2][0] == delimiter[0]
                    and len(marker[2]) >= len(delimiter) and not marker[3].strip()):
                if language in SHELLS:
                    shell_count += 1
                    error = syntax_check(language, body)
                    if error:
                        errors.append(f"{path.name}:{start}: {error}")
                fence = None
            else:
                body.append(line[min(indent, len(line) - len(line.lstrip(" "))):])
            continue

        if marker:
            indent, delimiter, info = marker.groups()
            words = info.split(maxsplit=1)
            language = words[0].lower() if words else ""
            if len(indent) > 3 or "\t" in indent:
                errors.append(f"{location}: use a fence with zero to three leading spaces")
            if language not in SHELLS and language not in DISPLAY:
                errors.append(f"{location}: label the fence bash, shell, sh, zsh, text, or json")
            if delimiter[0] == "`" and "`" in info:
                errors.append(f"{location}: use a fence info string without backticks")
            fence = (len(indent), delimiter, language, number, [])
            previous = ""
            continue
        if re.match(r"\s*(?:>\s*|[-+*]\s+|\d+[.)]\s+)+(?:[`~]{3,}|#{1,6}\s)", line):
            errors.append(f"{location}: move nested fences or headings to their own block")
            continue
        if re.match(r"^(?: {4}| *\t)[ \t]*\S", line):
            errors.append(f"{location}: use a labeled fence for indented code")
            continue

        heading = HEADING.fullmatch(line)
        if heading:
            title = heading[1].strip()
            if not HEADING_TEXT.fullmatch(title) or not re.search(r"[A-Za-z0-9]", title):
                errors.append(f"{location}: use a plain ATX heading with letters, digits, spaces, commas, periods or hyphens")
            else:
                anchor = title.lower().replace(",", "").replace(".", "").replace(" ", "-")
                if not ANCHOR.fullmatch(anchor) or anchor in anchors:
                    errors.append(f"{location}: use a unique heading with a simple anchor")
                anchors.add(anchor)
        elif previous and re.fullmatch(r" {0,3}(?:=+|-+)\s*", line):
            errors.append(f"{location}: use a plain ATX heading instead of a Setext underline")
        previous = line.strip() if not heading else ""

        try:
            prose = remove_inline_code(line)
        except ValueError as exc:
            errors.append(f"{location}: {exc}")
            continue
        # Escaped brackets are literal. Parse supported links before checking
        # the remaining markup for forms that would escape validation.
        prose = re.sub(r"\\[\[\]]", "", prose)
        for match in LINK.finditer(prose):
            links.append((number, match[1] or match[2]))
        remainder = LINK.sub("", prose)
        if "[" in remainder:
            errors.append(f"{location}: unsupported link markup; use [label](Page#anchor) or [[Page-Name]]")
        if re.search(r"<(?:[A-Za-z/!?]|\w+@)", remainder):
            errors.append(f"{location}: unsupported HTML, autolink or custom anchor; use a plain heading or Markdown link")

    if fence is not None:
        errors.append(f"{path.name}:{fence[3]}: unclosed code fence")
    return anchors, links, shell_count


def main(root=ROOT):
    errors = []
    pages = {}
    links = {}
    shell_count = 0
    for path in sorted(root.glob("*.md")):
        name = path.stem
        if name not in NAVIGATION and not PAGE_NAME.fullmatch(name):
            errors.append(f"{path.name}: invalid page name")
        pages[name], links[name], count = inspect_page(path, errors)
        shell_count += count

    content = pages.keys() - NAVIGATION
    routes = {name: set() for name in NAVIGATION}
    internal = 0
    external = set()
    for source, destinations in links.items():
        for line, destination in destinations:
            if destination.startswith(("https://", "http://")):
                external.add(destination)
                continue
            internal += 1
            target, separator, anchor = destination.removeprefix("./").partition("#")
            target = target or source
            if target not in content or (separator and anchor not in pages[target]):
                errors.append(f"{source}.md:{line}: unresolved wiki link {destination}")
            elif source in routes and not separator:
                routes[source].add(target)

    for page in sorted(content - routes["_Sidebar"]):
        errors.append(f"{page}.md: missing page link from _Sidebar.md")
    if "Home" not in routes["_Footer"]:
        errors.append("_Footer.md: add a link to Home")
    if errors:
        print("\n".join(errors))
        return 1
    print(
        f"{len(content)} pages, {len(pages) - len(content)} navigation files, "
        f"{internal} internal links, {len(external)} external URLs listed, "
        f"{shell_count} shell blocks checked"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
