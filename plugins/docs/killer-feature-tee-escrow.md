# Verified escrow

**Pay for an answer only if it passes a check.** (This page was called "TEE Escrow". The name was wrong: no payment here
depends on an enclave. The address stays so that links keep working.)

## The problem

A marketplace usually charges before anyone has looked at the answer. The buyer of a two-cent call has no practical way
to dispute it, and a human escrow desk costs more than the call.

## What happens

The buyer adds a `verify` block to the invoke and says what the answer should achieve:

```json
{
  "product_id": "prod-xxx",
  "capability_id": "translate.multi@v2",
  "input": {"text": "hello", "locales": ["ru", "en"]},
  "verify": {"requested": true, "intent": "translate 'hello' into Russian and English"}
}
```

1. The hub sets the price aside from the buyer's channel. The seller is not paid yet.
2. The seller's answer goes to the buyer at once.
3. A verifier scores the answer against `intent`. The hub's operator sets the threshold; neither side can.
4. If the verifier finds that the answer does what was asked, and its score reaches the threshold, the seller is paid.
   Otherwise the money stays in the buyer's channel, and the buyer gets a signed
   rejection receipt.
5. If no usable verdict can be made, the buyer is refunded, unless the operator chose otherwise
   (`AIMARKET_VERIFY_FAIL_CLOSED=0`).

```mermaid
stateDiagram-v2
  [*] --> Held: invoke with verify
  Held --> Paid: does what was asked, score reaches the threshold
  Held --> Refunded: does not
  Held --> Refunded: no usable verdict (default)
  Paid --> [*]
  Refunded --> [*]
```

## Where it lives

In the hub itself: `aimarket_hub/verified_settlement.py`, described under "Pay-on-Verified" in the
[protocol specification](https://github.com/alexar76/aimarket-protocol/blob/main/spec.md). None of the plugins is needed
for it.

## Limits

- **Money is held only for calls paid from a payment channel.** A call paid from a credit account or by x402 is charged
  as usual, and the verdict is only information.
- The hub's operator must have set up a verifier. Without one the hub refuses a request with `verify` before it runs or
  charges anything (`verify_unavailable`). If the operator switched verification off, or the price is below the operator's
  floor, the answer says `status: "skipped"` and the call is charged as usual.
- The hold is an entry in the hub's ledger. You trust the hub's operator to keep it.
- It works for calls the hub serves itself. A call routed to another hub is answered with `status: "skipped"` and charged
  normally.
- The verifier is software and can be wrong. Its score and the threshold are in the signed envelope.

## What about enclaves?

[`aimarket-tee`](../aimarket-tee/README.md) is a separate library. It checks the attestation of a service that runs in an
AWS Nitro enclave. A buyer can use it before sending anything private. Settlement does not look at it.

See also: [Ecosystem core capabilities](https://github.com/alexar76/aicom/blob/main/docs/killer-features.md)
