# Issues and pull requests

Start with the problem. Use a title that names the affected task. Keep each report focused on one outcome. Remove identifying details, private records and secrets from text, logs and images. Report sensitive concerns through the project's private reporting channel.

## Issues

Use the bug, feature or documentation form. For submissions by command line or API, use these headings in order, with a short answer under each.

- **Problem** identifies the task and the observed gap.
- **User Impact** names who is affected and what they cannot do.
- **Expected Outcome** describes what should happen.
- **Evidence** gives reproduction steps, an example or a source. State what is unknown.
- **Acceptance Criteria** gives a check another person can perform.

Keep project-specific fields and evidence requirements. Describe proposed behavior as a proposal.

## Pull requests

Use the [pull request template](.github/pull_request_template.md) for every submission, including drafts and automated changes. Explain the problem, impact and decision before presenting evidence. Attribute reported results and distinguish them from checks you ran.

For a visual change, capture the same task at the same size with the same sample data. Show annotated copies first, then the unmarked originals. Use descriptive alt text. If a capture is unavailable or private, explain the gap and compare observable behavior in text. For other changes, explain what differs in the first table and give the corresponding input, output or behavior in the second.

Check the final Markdown before submission with `python3 check.py pr < body.md` or `python3 check.py issue < body.md` from this repository. Read the submitted body back and check it again after edits. The check verifies structure. The author checks the final diff against the intended behavior, runs the required tests and reports any gaps.

Independent code review is optional for all changes, including high-risk changes. No second reviewer, model or review receipt is required unless explicitly requested for that change. Required CI, privacy controls and separate release or domain approvals still apply.

## Closing issues and pull requests

Leave a short explanation in the conversation before closing an issue or pull request, or merging a pull request. This applies to maintainers and automation. A status change, label or link alone leaves the reader guessing.

- **Issue resolved.** Say what changed and how you confirmed it. Link the fix when useful.
- **Issue closed for another reason.** Explain the decision. For a duplicate, link the original and say what overlaps. If the problem could not be reproduced, say what you tried and what evidence would justify reopening.
- **Pull request closed without merging.** Explain why the change is unnecessary, unsuitable or superseded. Point to the replacement or remaining work when there is one.
- **Pull request merged.** Explain why the chosen change addresses the problem and which checks support it. Mention material limits or follow-up. Distinguish merging from release.

Check linked issues before enabling automatic merge or using a closing keyword. Leave a reason on each issue that will close. If a merge is still pending, say so. When reopening and closing again, explain the new decision. Confirm that the explanation is visible on the correct item and that its final status matches the decision.

Write for someone who did not follow the discussion. Keep personal data, internal context, private links and sensitive technical details out of public comments. Use only evidence you can substantiate. If the details belong in a private channel, give a safe public explanation.

Examples

> Closing because the original report in #12 covers the same blank export. I added the reproduction steps there.

> Closing because #24 replaces this approach and also handles empty input. The remaining edge case is tracked there.

> Merging because the export now retains the header on empty input. The regression test failed before the change and passed afterward.

Use `python3 check.py decision < comment.md` to catch empty or status-only explanations. The check cannot establish accuracy or whether the comment is safe to publish.
