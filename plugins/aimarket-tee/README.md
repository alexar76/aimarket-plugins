# aimarket-tee

**Checks AWS Nitro Enclaves attestation documents, and signs receipts for calls that run inside an enclave.**

It is a library. The code is `aimarket_hub.tee_attestation`; this package re-exports it and lists it in a hub's plugin
catalogue. Installing it changes nothing about how a hub serves calls: it adds no route and no invoke hook, and it does
not attach an attestation to anybody's answer. No capability we operate runs in an enclave today.

## Documentation

| Document | Description |
|----------|-------------|
| [User guide](docs/user-guide.md) | Install, settings, what each refusal means |
| [User cases](docs/user-cases.md) | When it helps and when it does not |
| [SDK integration](docs/sdk-integration.md) | Checking the receipts from TypeScript, Dart and Rust |

## Installation

```bash
pip install "aimarket-tee>=3.0"
```

Versions before 3.0, and `aimarket-hub` before 3.28.0, are not fit for this purpose. See [What changed](#what-changed-in-30).

## Check an enclave before you send it anything

The enclave asks its hypervisor (the NSM device) for an attestation document and gives it to you in base64. You bring
two things of your own: the measurement of the image you trust, and a fresh nonce.

```python
from aimarket_tee.tee_attestation import verify_nitro_attestation

result = verify_nitro_attestation(
    document_b64,
    expected_pcr0=pcr0_of_the_image_you_built,   # hex, printed by `nitro-cli build-enclave`
    expected_nonce=nonce,                        # the bytes you asked the enclave to include
)
if not result["valid"]:
    raise SystemExit(result["reason"])
enclave_key = result["public_key"]               # base64: what this key signs comes from that image
```

A document is refused unless:

- it is a COSE_Sign1 message with ES384 in the shape AWS documents, and nothing in it is malformed;
- its certificate chain starts at the AWS Nitro root, by the fingerprint AWS publishes, and every certificate is valid
  now and allowed to issue or to sign;
- the last certificate's key signed exactly this document;
- it is at most 5 minutes old (`max_age_s`) and carries your nonce, when you gave one;
- the enclave does not run in debug mode;
- its PCRs are the ones you expect. PCR0 (the image) or PCR8 (its signing certificate) is required: AWS signs documents
  for every customer's enclave, so without one of them a valid document only says that some enclave exists.

Certificate revocation is not checked: AWS keeps no revocation list for these certificates, and
[its rules](https://github.com/aws/aws-nitro-enclaves-nsm-api/blob/main/docs/attestation_process.md) say to leave that
check off.

## Inside the enclave: run a call and sign a receipt

The service refuses to run anything unless the document verifies and carries the service's own signing key in its
`public_key` field. Then it calls your function and signs what went in and what came out.

```python
from aimarket_tee.tee_attestation import TEEAttestationService

service = TEEAttestationService(signer)          # an aimarket_hub Signer whose key exists only in the enclave
answer = service.execute_with_attestation(
    capability_id="legal.review@v1",
    product_id="prod-legal",
    input_payload={"clause": "..."},
    code_identifier="legal-review-2.0.0",
    price_usd=5.00,
    attestation_doc_b64=document_b64,            # asked for with public_key=<the signer's key>
    expected_pcrs={0: pcr0_of_this_image},
    run=review,                                  # your function: takes the input, returns the result
)
if answer["success"]:
    answer["result"], answer["receipt"], answer["enclave_public_key"]
```

The receipt names the attestation, the capability, the price, and the SHA-256 of the input and of the output (over their
RFC 8785 bytes, so that a client in any language gets the same digest). The three AIMarket SDKs check it. `product_id` and
`latency_ms` stand beside them for convenience and are not signed.

## Without the hardware

`AIMARKET_TEE_SOFTWARE_OK=1` makes the service sign the same shapes with an ordinary key, for development. The answer
says `"security": "software"` and carries a warning. It proves nothing about where the code ran, and a hub in production
(`AIFACTORY_PROD=1`) ignores the switch.

## What it does not do

- **Only AWS Nitro.** Intel TDX, AMD SEV-SNP and Azure are names in the data model without a verifier. An attestation that
  names one is refused.
- **It does not start enclaves**, move your code into one, or encrypt what you send. The enclave operator must terminate
  the encryption inside the enclave, for example with a key from the document; otherwise its host reads the input.
- **It proves which image ran, not that the image is good.** Read or rebuild the image behind a PCR0 before trusting it.
- **It does not make a service compliant** with GDPR, HIPAA, FedRAMP or anything else. An attestation can be one piece of
  evidence in your own assessment.

## What changed in 3.0

- The Nitro check is new. The one before loaded the root certificate and never compared the document's chain with it, so
  with a root configured (`AIMARKET_TEE_NITRO_ROOT_CERT…`) it accepted a document signed by any self-made certificate. It
  also could not read a genuine document. Without a root configured it refused everything.
- `execute_with_attestation` runs your function. It used to return a ready-made "executed" answer without running
  anything, with an unsigned receipt and statements about GDPR, HIPAA and FedRAMP that nothing supported.
- This page described automatic attestation on every call and Intel TDX. Neither existed.

## License

MIT · Maintained by AI-Factory
