"""Check an issue, pull request or decision comment on standard input."""

import argparse
import re
import sys

PR = ("What Problem This Solves", "User Impact", "Why This Change Was Made",
      "Evidence", "Annotated comparison", "Clean comparison")
ISSUE = ("Problem", "User Impact", "Expected Outcome", "Evidence", "Acceptance Criteria")
EMPTY = {"", "-", "tbd", "todo", "n/a", "none", "_no response_", "not applicable", "..."}


def visible(text: str) -> str:
    """Ignore instructions and prevent example headings in code from counting."""
    lines: list[str] = []
    fence = ""
    for line in re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.S).splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = ""
            elif line.strip():
                lines.append("    " + line)
        elif start := re.match(r" {0,3}(`{3,}|~{3,})", line):
            fence = start[1]
        else:
            lines.append(line)
    return "\n".join(lines)


def filled(text: str) -> bool:
    return text.strip().casefold() not in EMPTY


def comparison(text: str) -> bool:
    rows = text.splitlines()
    for i, row in enumerate(rows[:-2]):
        if not re.fullmatch(r"\|\s*Before\s*\|\s*After\s*\|", row.strip(), re.I):
            continue
        if not re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|){2}", rows[i+1].strip()):
            continue
        pair = re.fullmatch(r"\|(.+?)(?<!\\)\|(.+?)\|", rows[i+2].strip())
        if pair and all(filled(cell) and not re.search(r"(?<!\\)\|", cell)
                        for cell in pair.groups()):
            return True
    return False


def validate(kind: str, body: str) -> None:
    if kind == "decision":
        explanation = re.sub(r"<!--.*?(?:-->|\Z)", "", body, flags=re.S)
        explanation = re.sub(r"(?m)^\s*>.*$", "", explanation)
        explanation = re.sub(r"(?i)https?://\S+|(?:[\w.-]+/[\w.-]+)?#\d+", "", explanation)
        words = re.findall(r"[^\W\d_]+", explanation.casefold())
        status = {"close", "closed", "closing", "merge", "merged", "merging",
                  "issue", "pr", "pull", "request", "this", "the", "as", "because",
                  "completed", "complete", "duplicate", "done", "fixed", "resolved",
                  "not", "planned", "stale", "superseded", "by", "of", "tbd", "todo",
                  "reason", "no", "longer", "needed", "thanks", "lgtm", "see",
                  "it", "is", "has", "been", "now", "was", "already", "for", "a",
                  "an", "to", "in", "that", "response", "applicable", "n", "na"}
        if not filled(explanation) or len(set(words) - status) < 2:
            raise ValueError("Explain why this item should close or merge")
        return
    if kind not in ("pr", "issue"):
        raise ValueError("Expected pr, issue or decision")
    text = visible(body)
    headings = list(re.finditer(r"^(#{1,6})[ \t]+(.+?)\s*$", text, flags=re.M))
    names = PR if kind == "pr" else ISSUE
    index = 0
    for position, name in enumerate(names):
        levels = (2, 3) if kind == "issue" else (3,) if position >= 4 else (2,)
        while index < len(headings) and headings[index][2] != name:
            index += 1
        if index == len(headings) or len(headings[index][1]) not in levels:
            raise ValueError(f"Missing or out of order: {name}")
        start = headings[index].end()
        index += 1
        end = headings[index].start() if index < len(headings) else len(text)
        section = text[start:end]
        if not filled(section):
            raise ValueError(f"Complete the {name} section")
        if kind == "pr" and position >= 4 and not comparison(section):
            raise ValueError(f"Fill both Before and After cells in {name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("pr", "issue", "decision"))
    try:
        validate(parser.parse_args().kind, sys.stdin.read())
    except ValueError as error:
        sys.exit(str(error))
