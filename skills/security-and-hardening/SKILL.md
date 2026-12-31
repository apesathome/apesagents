---
name: security-and-hardening
description: Hardens code against vulnerabilities when handling untrusted input, authentication, sessions, sensitive data, external integrations, file uploads, or dependencies. Use when building or reviewing features that accept untrusted data, manage credentials or personal data, or triaging package-manager audit findings and supply-chain risk.
license: MIT
---

# Security and Hardening

Adapted and trimmed from Addy Osmani's `agent-skills` (MIT; see the
bundled `LICENSE.txt`). The upstream reference patterns were folded
into this file rather than bundled separately.

## Overview

Security-first development: treat every external input as hostile,
every secret as sacred, and every authorization check as mandatory.
Security is a constraint on code that touches user data,
authentication, files, or external systems — not a phase added at
the end. Controls chosen without a threat model are guesses.

## When to Use

- Building or reviewing anything that accepts user input
- Implementing authentication, authorization, or sessions
- Storing or transmitting sensitive or personal data
- Integrating external APIs, webhooks, callbacks, or file uploads
- Adding or auditing dependencies and supply-chain risk

## Process: Threat Model First

1. **Map the trust boundaries.** Where does untrusted data cross
   in? HTTP requests, forms, uploads, webhooks, third-party APIs,
   queues, LLM output — and local values that only look internal
   because the OS handed them over (another process's command line
   or environment, filenames on shared volumes, paths in job
   payloads). Trust follows who *wrote* a value, not the channel.
2. **Name the assets.** Credentials, personal/payment data, admin
   actions, money movement — what is worth stealing or breaking?
3. **Run STRIDE over each boundary** — a quick lens, not a ceremony:

   | Threat | Ask | Typical mitigation |
   |---|---|---|
   | Spoofing | Can someone impersonate a user/service? | Authentication, signature checks |
   | Tampering | Can data be altered in transit/at rest? | Integrity checks, parameterized queries, HTTPS |
   | Repudiation | Can an action be denied later? | Audit logging of security events |
   | Information disclosure | Can data leak? | Encryption, field allowlists, generic errors |
   | Denial of service | Can it be overwhelmed? | Rate limits, input caps, timeouts |
   | Elevation of privilege | Can a user gain rights they shouldn't? | Authorization checks, least privilege |

4. **Write abuse cases next to use cases.** For each feature ask
   "how would I misuse this?" — then make that the first test.

If you cannot name a feature's trust boundaries, you are not ready
to secure it; most breaches begin in design, not code.

## The Three-Tier Boundary System

**Always do:** validate all external input at the boundary;
parameterize every query (never concatenate input into SQL, NoSQL,
or shell); encode output through framework auto-escaping; use
HTTPS externally; hash passwords (bcrypt ≥12 rounds, scrypt, or
argon2 — never plaintext); set security headers (CSP starting from
`default-src 'self'`, HSTS, `X-Content-Type-Options`,
`X-Frame-Options`); session cookies `httpOnly`, `secure`,
`sameSite=lax|strict` with bounded `maxAge`; run the detected
package manager's native audit against the committed lockfile
before every release.

**Ask first (human approval):** new/changed authentication flows;
storing new categories of sensitive data; new external
integrations; CORS changes; new upload handlers; rate-limit
changes; granting elevated permissions or roles.

**Never do:** commit secrets; log sensitive data; trust
client-side validation as a boundary; disable security headers for
convenience; use `eval()` or raw HTML with user data; store
sessions in client-accessible storage; expose stack traces or
internal error details to users.

## Hardening Controls

- **Injection, XSS, access control.** Parameterize every query;
  never build shell commands from input strings. Encode output via
  auto-escaping; sanitize with an allowlist sanitizer if raw HTML
  is unavoidable. Check authorization on *every* request — the
  user must own or be permitted on the specific resource (IDOR),
  not merely be authenticated.
- **Authentication and sessions.** Password hashing as above;
  session secrets from the environment, never code. Bounded
  session lifetime.
- **Headers, CORS, responses.** Security headers on every response
  (framework/helmet equivalent), tightened not loosened. CORS from
  an explicit configured origin list — never `*` with credentials.
  Strip sensitive fields before any response; error bodies generic,
  internals to server logs only.
- **Input validation and uploads.** Validate at the boundary with a
  schema (allowlisted shape, lengths, enums, formats); downstream
  code uses only the parsed, typed value. Uploads: allowlist MIME
  types, cap size, verify content where it matters — the extension
  proves nothing.
- **Server-side fetches (SSRF).** Any user-influenced URL (webhooks,
  import-from-URL, proxies, previews) must allowlist scheme and
  host, resolve *all* DNS answers and reject private/reserved
  addresses (loopback, link-local, private, unique-local; IPv4 and
  IPv6), and forbid redirects. DNS-rebinding TOCTOU remains: pin
  the resolved IP or filter through an agent on high-risk surfaces.
- **Destructive operations on derived paths.** A delete/move/
  overwrite is only as safe as the value naming its target — and
  trust follows who wrote that value. Before operating, require:
  the resolved target (symlinks resolved) under an allowlisted
  root, at least one level *below* that root, and ownership
  evidence read *before* the operation. On refusal, log and stop —
  never fall back to a broader default path.
- **Rate limiting.** Limit the API generally and auth endpoints
  strictly (about 10 attempts per 15 minutes). In-memory counters
  silently multiply per process; back the limiter with a shared
  store once more than one process serves traffic.
- **Secrets.** From the environment. `.env.example` committed with
  placeholders; real `.env*` and key material gitignored; grep the
  staged diff before committing. A secret that reaches a remote is
  compromised: rotate it first, then purge history.
- **Dependencies and supply chain.** (1) Find the installation
  boundary that owns the lockfile; corroborate manager version
  across lockfile and CI; stop on competing lockfiles. (2) Block
  dependency install scripts before first execution; inspect and
  approve the minimum, commit the policy, verify with a clean
  frozen install — never blanket-approve. (3) Run the native audit
  against the committed lockfile before every release; triage
  critical/high by reachability; never apply forced remediation
  automatically — preview, read changelogs, test each upgrade, and
  document deferrals with a reason and review date. (4) Audits
  match only known advisories: review new dependencies, lockfile
  diffs, and script-policy changes for ownership, maintenance,
  release age, provenance, and typosquatting; verify registry
  signatures where supported.
- **Personal data and privacy.** Hardening asks "can an attacker
  read it?"; privacy asks "should we hold it at all, and how
  long?" Classify fields as added (non-personal, PII, sensitive);
  collect only against a stated purpose; set retention up front
  and actually delete (backups, caches, indexes, analytics
  copies); design so export/correction/deletion work end-to-end.
  Sending personal data to an analytics or LLM vendor is sharing:
  it needs consent and a data-processing agreement.
- **AI/LLM features.** Model output is untrusted input: never into
  `eval`, SQL, a shell, the DOM, or a file path — parse
  defensively, validate against a schema, then encode. Text in the
  context (user messages, fetched pages, documents) can carry
  instructions; the system prompt is not a security boundary, so
  enforce permissions in code. Keep secrets, other tenants' data,
  and the full system prompt out of context; scope tool
  permissions, validate every tool argument, confirm destructive
  actions, cap tokens/rate/recursion, and partition retrieval
  indexes per tenant.

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "This is an internal tool, security doesn't matter" | Internal tools get compromised; attackers target the weakest link. |
| "We'll add security later" | Retrofitting is far harder than building it in. |
| "The framework handles security" | Frameworks provide tools, not guarantees. |
| "The audit passed, so the dependency is safe" | Audits match known advisories; they miss new malicious packages and unreviewed install scripts. |
| "It's just LLM output, it's only text" | That text can be a SQL statement, a script tag, or a shell command. |
| "Collect it now, we might need it later" | Data you don't hold can't be breached. "Might need it" is breach scope, not a purpose. |

## Red Flags

- Input passed directly to queries, shell commands, or HTML rendering
- Destructive filesystem operations on derived paths guarded only by a shape check
- Secrets in source or commit history; endpoints without auth checks
- Wildcard CORS; no rate limiting on auth endpoints (or in-memory limiting across instances)
- Stack traces/internal errors exposed; server fetches of user URLs without allowlists
- Known critical dependency vulnerabilities, competing lockfiles, blanket-approved install scripts
- LLM output flowing into queries, DOM, shell, or `eval`; secrets or system prompts in LLM context
- Personal data with no purpose, retention limit, or deletion path

## Verification

After implementing security-relevant code:

- [ ] Native audit has no unmitigated reachable critical/high findings; lockfile preserved, dependency scripts gate-kept
- [ ] No secrets in source or git history (staged diff grepped)
- [ ] All user input validated at system boundaries; destructive ops resolve symlinks and verify root/depth/ownership first
- [ ] Authentication and per-resource authorization checked on every protected endpoint
- [ ] Security headers present; error bodies generic; rate limiting shared-store backed where multi-instance
- [ ] Server-side fetches allowlisted (no SSRF); LLM output validated and encoded before use (if present)
- [ ] Personal data classified, minimized to a stated purpose, retention set; deletion/export work end-to-end
