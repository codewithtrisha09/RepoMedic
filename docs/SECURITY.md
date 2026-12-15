# RepoMedic — Security and Threat Model

## Security Scope

RepoMedic is an educational local development application.
It is not a production-grade execution sandbox or
authenticated multi-user service.

## Protected Assets

- Original repository source files.
- Gemini API credentials.
- Local environment variables.
- Patch integrity.
- Persistent task records.
- Developer approval decisions.

## Threat Model

| Threat | Implemented Mitigation | Residual Risk |
|---|---|---|
| Path traversal | Path and patch validation | Additional adversarial testing required |
| Credential exposure | Sensitive-file filtering | Heuristic detection can miss secrets |
| Malicious generated code | Restricted AST validation and trusted fixtures | Not comprehensive sandboxing |
| Unapproved execution | Explicit patch approval | Local application trust assumptions |
| Patch modification | Patch identity and integrity checks | Further adversarial testing required |
| Infinite repair loops | Bounded repair attempts | Provider delays remain possible |
| Excessive execution | Subprocess timeout and output limits | Hard memory isolation unavailable |
| Original source modification | Disposable workspaces | Not OS-level isolation |
| Provider outage | Bounded retries and paused tasks | External availability dependency |
| Unauthorized remote access | Loopback-only development setup | No application authentication |
| Prompt injection | Deterministic validation and human review | No comprehensive injection defence |

## Execution Boundary

Automated test execution is restricted to controlled
synthetic fixtures.

Other repositories receive repair proposals only.

Disposable directories and ordinary subprocesses must
not be treated as secure sandboxes.

## Human Approval

Every executable patch requires explicit approval.

Revised proposals require fresh approval.

RepoMedic does not automatically merge, commit or push
generated changes.

## Privacy

Live Gemini requests require reviewed public or
synthetic source code.

Never submit credentials, sensitive source code or
private repositories.

Provider data processing remains subject to the
applicable Google Gemini data-use policy.

## Credential Management

- Store API credentials in the local .env file.
- Never commit actual credentials.
- Keep runtime databases and private evidence local.
- Review staged changes before publishing.

## Security Verification

The latest application regression suite recorded:

- 28 passed.
- 0 failed.
- 1 skipped.

The skipped linked-directory test required Windows
symlink creation privileges.

A skipped test is not a successful security verification.

## Outstanding Security Work

- Secure operating-system or container isolation.
- Network isolation.
- Hard memory limits.
- Comprehensive process-tree containment.
- Stronger secret detection.
- Authentication and authorization.
- Additional adversarial security testing.
- Multi-process concurrency controls.

## Responsible Usage

Run RepoMedic locally against reviewed repositories.

Do not expose the backend to untrusted networks.

Do not enable arbitrary untrusted code execution.

Review exported patches before applying them manually.