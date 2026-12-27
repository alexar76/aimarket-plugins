# Security Policy — aimarket-tee

## Reporting a Vulnerability

**Do not open a public issue for security bugs.**

Email: **qwezzy721@gmail.com**

We acknowledge within 48 hours and share a fix timeline.

## Scope

- The check of AWS Nitro attestation documents and of enclave signatures (`aimarket_hub.tee_attestation`,
  `aimarket_hub.nitro_attestation`)
- A document, attestation or receipt that is accepted and should not be

## Out of Scope

- Third-party dependencies (report upstream)
- Issues requiring physical access to user hardware
- Social engineering

## Supported Versions

| Version | Supported |
|---------|-----------|
| 3.x with `aimarket-hub` 3.28.0 or later | yes |
| 2.x | no: the Nitro check could be passed by a forged document |

## Disclosure

Coordinated disclosure preferred. We credit researchers in release notes when permitted.
