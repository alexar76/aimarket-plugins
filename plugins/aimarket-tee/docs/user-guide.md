# aimarket-tee — User Guide

## What it does

Checks AWS Nitro Enclaves attestation documents and signs receipts for calls that run inside an enclave. It is a library:
it adds no route and no invoke hook to a hub.

## Installation

```bash
pip install "aimarket-tee>=3.0"
```

On a hub it also appears in the plugin catalogue:

```bash
curl http://localhost:9080/ai-market/v2/plugins | jq '.plugins[] | select(.name=="aimarket-tee")'
```

## Settings

| Variable | Description |
|----------|-------------|
| `AIMARKET_TEE_NITRO_ROOT_CERT_PATH` | PEM file of the root to trust instead of AWS's Root-G1 (another AWS partition). If it cannot be read, everything is refused |
| `AIMARKET_TEE_NITRO_ROOT_CERT` | The same certificate as PEM text; the path wins |
| `AIMARKET_TEE_SOFTWARE_OK` | `1`: sign with an ordinary key, for development. Proves nothing; ignored when `AIFACTORY_PROD=1` |

The default root is the one AWS publishes, checked by its SHA-256 fingerprint
([AWS: verifying the root of trust](https://docs.aws.amazon.com/enclaves/latest/user/verify-root.html)). Nothing needs
to be configured for it.

## What a refusal means

`verify_nitro_attestation` never raises for bad input. It returns `{"valid": false, "reason": "..."}`:

| The reason mentions | What to look at |
|---------------------|-----------------|
| `no expected PCR0 or PCR8` | Pass the measurement of the image you trust |
| `trusted AWS root` | The chain is not AWS's, or it is another partition's: set the root |
| `not valid at this time` | An old document, or a wrong clock. Certificates of an enclave live for hours |
| `s old` | The document is older than `max_age_s` (300) |
| `this nonce` | The document answers another request: a replay, or the enclave did not include your nonce |
| `debug mode` | The enclave runs with `--debug-mode`; its host can read it |
| `not the expected measurement` | Another image runs there |
| `does not verify` | The document or a certificate was changed |

## More

- [SDK integration](sdk-integration.md)
- [User cases](user-cases.md)
- [README](../README.md)
