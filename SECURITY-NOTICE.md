# SECURITY NOTICE

This repository is an **intentionally vulnerable** demo target maintained by Scantonomous.

## Purpose

The code and pinned dependencies in this repository are deliberately insecure. The
repository exists solely as a fixed input to demonstrate the Scantonomous scanning
flow (GitHub → pull request → automated scan report) during recorded product demos.

## What this means

- Do **not** deploy this code anywhere.
- Do **not** install the pinned dependencies on a host you care about — pin versions
  here contain known CVEs and `npm install` / `pip install` may execute install-time
  hooks from unmaintained packages.
- Do **not** import any module or copy any function from this repository into another
  project. The patterns here are anti-patterns by design.
- Do **not** open exposed network ports if you do choose to run an app locally for
  debugging the demo flow.

## If you found this repository unexpectedly

You probably came here via a Scantonomous-generated PR or finding link. The findings
the scanner reports against this repo are real — but the repository is a demo target,
not a customer codebase, and there is nothing to remediate. The "fixes" would amount
to deleting the demo content, which would defeat its purpose.

## Reporting

If you believe content in this repository has been used outside of its demo context,
or has been forked and presented as production code, email security@scantonomous.com.
