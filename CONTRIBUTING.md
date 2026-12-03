# Issues and pull requests

Start with the problem. Use a title that names the affected task. Keep each report focused on one outcome. Remove identifying details, private records and secrets from text, logs and images. Report sensitive concerns through the project's private reporting channel.

## Issues

Use the bug, feature or documentation form. For submissions by command line or API, use these headings in order, with a short answer under each.

- **Problem** identifies the task and the observed gap.
- **User Impact** names who is affected and what they cannot do.
- **Expected Outcome** describes what should happen.
- **Evidence** gives reproduction steps, an example or a source. State what is unknown.
- **Acceptance Criteria** gives a check another person can perform.

Keep project-specific fields and review requirements. Describe proposed behavior as a proposal.

## Pull requests

Use the [pull request template](.github/pull_request_template.md) for every submission, including drafts and automated changes. Explain the problem, impact and decision before presenting evidence. Attribute reported results and distinguish them from checks you ran.

For a visual change, capture the same task at the same size with the same sample data. Show annotated copies first, then the unmarked originals. Use descriptive alt text. If a capture is unavailable or private, explain the gap and compare observable behavior in text. For other changes, explain what differs in the first table and give the corresponding input, output or behavior in the second.

Check the final Markdown before submission with `python3 check.py pr < body.md` or `python3 check.py issue < body.md` from this repository. Read the submitted body back and check it again after edits. The check verifies structure. Reviewers still need to evaluate the evidence.
