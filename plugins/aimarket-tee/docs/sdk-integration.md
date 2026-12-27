# aimarket-tee — SDK Integration

## Two steps, two places

1. **Get the enclave's key from a document you checked.** That is this package's `verify_nitro_attestation`, in Python.
   It returns the key as `public_key`. The SDKs do not read AWS documents.
2. **Give that key and the code hash you trust to the SDK.** It then checks every attestation and receipt the enclave
   signs. Without either of them the SDK refuses everything.

```ts
// TypeScript, @aimarket/agent 0.5.0 or later
const agent = new AimarketAgent({
  hubUrl,
  walletKey,
  enclavePublicKeys: { aws_nitro: enclaveKey },          // base64 or hex, from step 1
  trustedCodeHashes: { 'legal.review@v1': codeHash },    // SHA-256 of the service's code identifier
});

if (!agent.verifyTeeAttestation(attestation, 'legal.review@v1')) return; // before you send
// ... call the enclave ...
const ok = agent.verifyTeeReceipt(receipt, sentInput, receivedOutput, attestation, 'legal.review@v1');
```

`sentInput` and `receivedOutput` are the RFC 8785 texts of the two JSON values: keys sorted, no spaces. Dart and Rust have
the same calls; see the [SDK guide](https://github.com/alexar76/aimarket-sdks/blob/main/docs/en.md#5-tee-verification).

## What the enclave sends

| Object | Signed text |
|--------|-------------|
| Attestation | `platform:…\|enclave_id:…\|code_hash:…\|pcr0:…\|pcr1:…\|pcr2:…\|instance:…\|region:…\|timestamp:…\|ttl:…` |
| Receipt | `receipt_id:…\|attestation_id:…\|capability_id:…\|input_hash:…\|output_hash:…\|price_micro_usd:…\|timestamp:…` |

Both signatures are Ed25519, written `ed25519:<base64>`. A field that contains `|` is refused on both sides. A signed
example with the changes a client must refuse is in the SDK repository, `test-vectors/tee-receipt.json`.

## On a hub

The package registers no invoke hook. Hub answers carry no `tee_attestation` or `tee_receipt`: a service that runs an
enclave returns them itself.
