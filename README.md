# scantonomous-demo-target

> ⚠️ **INTENTIONALLY VULNERABLE — DO NOT DEPLOY**
>
> This repository contains code and pinned dependencies that are *deliberately* insecure.
> It exists only as a fixed target for demoing the [Scantonomous](https://scantonomous.com)
> GitHub → PR → scan flow. See [`SECURITY-NOTICE.md`](./SECURITY-NOTICE.md).

## What's in here

Two small, plausible-looking apps that share a "task management with file sharing"
product idea — enough surface area to host realistic-looking code paths that
Bandit, Semgrep, and OWASP Dependency-Check all have plenty to say about.

| Path | What it pretends to be | Tools targeted |
| --- | --- | --- |
| `python-app/` | Flask web app | Bandit, Semgrep (python), OWASP DC (pip) |
| `node-app/` | Express API | Semgrep (javascript), OWASP DC (npm) |

## Detection coverage (intended)

The code intentionally tries to trigger findings across several common categories so
the Scantonomous report has variety without being noise:

- Injection — SQL, OS command, code injection
- Unsafe deserialization
- Path traversal
- SSRF
- Crypto misuse — weak hashes, predictable randomness, disabled TLS verification
- Auth weaknesses — hardcoded secrets, weak JWT handling, broken authz checks
- Vulnerable dependencies — versions pinned to well-known CVEs

## Running

Don't.

(But if you really want to: each app has its own README with the usual `pip install`
or `npm install` invocation. Use a throwaway VM, never expose a port.)
