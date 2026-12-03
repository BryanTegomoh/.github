from pathlib import Path
import unittest

from check import ISSUE, PR, validate


def sample(names: tuple[str, ...], level: int = 2) -> str:
    return "\n".join(f"{'#' * level} {name}\n\nExample for {name}.\n" for name in names)


TABLE = "| Before | After |\n| --- | --- |\n| stale | current |"
BODY = sample(PR[:4]) + "".join(f"\n### {name}\n\n{TABLE}\n" for name in PR[4:])


class Check(unittest.TestCase):
    def test_pr(self) -> None:
        validate("pr", BODY.replace("\n", "\r\n"))

    def test_issue(self) -> None:
        for level in (2, 3):
            validate("issue", sample(ISSUE, level))

    def test_unfilled_or_out_of_order(self) -> None:
        for body in (sample(ISSUE[::-1]), sample(ISSUE[:-1]),
                     sample(ISSUE).replace("Example for Problem.", "_No response_"),
                     "<!--\n" + sample(ISSUE) + "\n-->", "~~~\n" + sample(ISSUE) + "\n~~~"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                validate("issue", body)

    def test_pr_failures(self) -> None:
        for body in (Path(".github/pull_request_template.md").read_text(),
                     BODY.replace("stale", "<!-- before -->"), BODY.replace("current", " "),
                     BODY.replace("Example for Evidence.", "TBD"), BODY.replace("### Clean", "## Clean"),
                     BODY.replace("After", "Before"), BODY.replace("### Annotated comparison", "")):
            with self.subTest(body=body), self.assertRaises(ValueError):
                validate("pr", body)
