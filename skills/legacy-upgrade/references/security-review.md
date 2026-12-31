# Security review

The review is done by reading the code. It finds a good share of the
problems, not all of them; the report says so. It changes no code: findings
go into UPGRADE-NOTES.md, the user chooses which to fix, and each fix is a
task of its own.

## Before reading

- Take the deployment and use from the inventory: internal or
  internet-facing, who provides input, which data it handles, what it
  connects to. Who can reach a piece of code decides how serious a weakness
  in it is.
- List where untrusted input enters: request parameters and bodies, uploaded
  files, files read from shared folders, command-line arguments, environment
  variables, messages from queues, data from other systems, database
  contents written by other software. Follow each into the code; that is
  where most findings are.
- Large code bases: review entry points and everything that handles input,
  authentication, files, processes, queries and secrets first, and list in
  the report what was not reviewed.

## Scan output from the user

If the user gives the output of a scanner (dependency audit, static
analysis, container scan), in any format:

- match each item to the code: is the package and version really the one in
  the lockfile, is the affected function used, can untrusted input reach it;
- mark each as **affected**, **not reachable** (say why), **fixed by the
  planned upgrade** or **unclear**;
- do not copy its severity blindly; rate it as below, in this deployment;
- note what the scan cannot see (code written in-house, configuration).

## Checklist

Read for these, per entry point and per place that handles input.

- **Injection**: SQL built by string concatenation or formatting; shell
  commands built from input (`system`, `exec`, `subprocess(shell=True)`,
  `Runtime.exec`, `Process.Start` with a command string); `eval` and
  dynamic code; template injection; LDAP, XPath and NoSQL queries built from
  input; header and log injection (newlines in input).
- **Unsafe deserialization**: `pickle`, `yaml.load` without a safe loader,
  Java `ObjectInputStream`, .NET `BinaryFormatter` and similar, PHP
  `unserialize`, Ruby `Marshal.load` or unsafe YAML, on any data that is not
  fully trusted.
- **Files and paths**: paths built from input without normalising and
  checking them (path traversal, `../`); uploads stored with their own name
  or in a web-served folder; archives extracted without checking entry paths;
  temporary files with fixed or guessable names; files created world-readable
  or world-writable.
- **XML**: parsers with external entities or DTDs enabled (XXE), which is
  the default in many older libraries.
- **Secrets**: passwords, keys, tokens and connection strings in code,
  configuration files, scripts, test data or the git history
  (`git log -p -S <word>` for words like `password`, `secret`, `key`,
  `token`). Report where they are, never repeat the value.
- **Cryptography**: MD5 or SHA-1 for passwords or signatures, unsalted
  password hashes, DES, 3DES, RC4, ECB mode, fixed or reused IVs, keys in the
  code, home-made encryption, non-cryptographic random numbers for tokens,
  passwords or IDs (`random` instead of `secrets`, `Math.random`,
  `java.util.Random`, `System.Random`, `rand()`).
- **TLS and connections**: certificate verification turned off
  (`verify=False`, trust-all managers, callbacks returning true), old
  protocol versions forced, plain HTTP or unencrypted database connections
  carrying credentials or personal data.
- **Authentication and access**: pages or endpoints without a check, checks
  only in the user interface, IDs from input used without checking ownership,
  passwords stored or compared in plain text, sessions that never expire,
  default accounts.
- **Web**: output not escaped for its context (XSS), state-changing requests
  without CSRF protection, `Access-Control-Allow-Origin: *` with
  credentials, redirects to a URL from input, missing security headers on an
  internet-facing site.
- **Error handling and logging**: stack traces or SQL errors shown to users;
  passwords, tokens or personal data written to logs; exceptions swallowed in
  security checks so a failure means access granted.
- **Resource use**: no limits on input size, upload size, loops or recursion
  driven by input, regular expressions that backtrack badly on crafted
  input.
- **Dependencies and runtime**: the runtime version itself (end of support
  means no security fixes), dependencies that are unmaintained, unpinned
  dependencies, packages loaded from paths or URLs at run time.
- **Running environment**: services running as root or administrator,
  containers with more rights than needed, debug modes or admin consoles left
  on in production configuration.

## Other issues

Report, at a lower priority and only where they matter for keeping the
software running: code that will break on the next version too, resource
leaks (files, connections) that grow with use, race conditions on shared
files, error handling that hides failures, hard-coded paths, hosts or dates
that will stop working. Not style, not naming, not "could be cleaner".

## Rating

- **High**: exploitable by someone who can reach it in this deployment, with
  serious impact (data exposed or changed, code executed, access gained).
- **Medium**: exploitable only with extra conditions (an authenticated user,
  access to the internal network, a specific configuration), or with limited
  impact.
- **Low**: a weakness that is hard to exploit here, or a hardening step.

When unsure whether something is reachable, rate it as if it is and say what
would lower it.

## Writing a finding

One row in the security findings table in UPGRADE-NOTES.md, with the detail
below it:

```markdown
### S<n>: <one-line title> (<High|Medium|Low>)

- Where: <file:line, or the function and file>
- What: <the weakness, in one or two sentences>
- How it could be used: <who, through which input, with what result, in this
  deployment>
- Fix: <the smallest change that removes it>
- Changes behaviour: <no, or what users or other systems would notice>
- Status: open
```

Status moves to `approved`, `fixed in task <ID>`, `accepted risk (<who,
date>)` or `not a problem (<why>)`. A fix that changes behaviour updates the
characterization tests in the same task, on purpose, with the change named
in the task's report.
