# Architecture and repository boundaries

## Purpose

This repository records the learning journey: what was explored, built, tested, corrected and learned through the TRTT Voyage / Diamond King collaboration.

## System position

This repository is one independently governed workspace in the TRTT Voyage ecosystem. DR-DK SOVEREIGN AI OS owns the central governance and routing layer. This repository owns only its own source, documentation, tests, issues, pull requests and release evidence.

## What belongs here

- Human–AI learning journal, milestones, lessons and project journey documentation.
- Repository-specific operating instructions and test evidence.
- Clear separation between implemented features, experiments, backlog and roadmap.

## What does not belong here

- Another repository's code or canonical history.
- Unredacted private conversations, credentials or personal records.
- Unsupported claims about readiness, revenue, traffic, user adoption or external service integrations.

## Change path

~~~text
Owner request → repository identity check → feature branch → scoped change
→ tests and review → pull request → approved integration → evidence record
~~~

Cross-repository work requires a written manifest naming each target repository and its individual scope. No implicit copying or fan-out is permitted.
