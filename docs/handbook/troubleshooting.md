# Troubleshooting

## MkDocs preview or build fails

- Install the pinned version: python -m pip install mkdocs==1.6.1.
- Run mkdocs build --strict from the repository root.
- Check the path and case of each file in mkdocs.yml.
- Keep rendered internal links within docs/; link to preserved Wiki or repository files using their GitHub URLs.

## A page or feature is missing

Check whether it is implemented on the current branch, whether it exists only in a roadmap/catalogue, and whether the required file was merged. Do not infer completion from a README or UI card.

## A test is unavailable

Record NOT TESTED and the exact missing runtime, dependency, permission or credential. Do not substitute an assumed result.

## Existing Wiki content differs from this handbook

Preserve the historical Wiki page. Record the discrepancy and propose a dated, reviewed update rather than deleting or silently replacing content.
