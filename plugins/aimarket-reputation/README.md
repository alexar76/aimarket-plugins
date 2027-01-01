# aimarket-reputation

## Documentation

| Document | Description |
|----------|-------------|
| [User guide](docs/user-guide.md) | Install, configure, verify plugin is loaded |
| [User cases](docs/user-cases.md) | Personas and cross-plugin workflows |
| [SDK integration](docs/sdk-integration.md) | Code examples and hook behavior |

---

**Library: an in-memory model of bonds, signed outcomes and disputes.**
It re-exports `aimarket_hub.reputation_oracle`. The classes run in your own process: a bond is a number you pass in,
nothing is read from a chain, and a slash lowers that number and pays nobody.

Installing the plugin changes nothing in a hub. The hub serves reputation and disputes itself, with or without it.

---

## What the hub does

- `GET /ai-market/v2/reputation/{hub_url}`: the trust score of a peer (age, bond estimate, success rate, volume) and
  `disputes_confirmed`.
- `POST /ai-market/v2/reputation/disputes`: a dispute about a call the hub served. The operator closes it as confirmed,
  rejected or withdrawn; no money moves. See
  [Disputes](https://github.com/alexar76/aimarket-hub/blob/main/docs/disputes.md) (hub 3.30.0 and newer).

---

## Installation

```bash
pip install aimarket-reputation
```

---

## Configuration

None. The library reads no environment variables except `AIMARKET_MAX_OPEN_DISPUTES`, the cap on disputes kept in
memory (2048).

---

## Example

Everything below happens in memory; `tx_hash` is stored as given and not checked.

```python
from aimarket_hub.signing import Signer
from aimarket_reputation.reputation_oracle import (
    ReputationOracle, OutcomeStatus
)

signer = Signer()
oracle = ReputationOracle(signer)

# 1. Provider stakes bond
bond = oracle.stake_bond(
    provider_hub="https://translate-pro.example.com",
    amount_usd=2000.0,
    token="USDT", chain="base",
    tx_hash="0x_on_chain_bond_deposit"
)
print(f"Bond: ${bond.amount_usd}")

# 2. Consumers invoke and sign outcomes
for i in range(100):
    oracle.record_outcome(
        invocation_id=f"inv_{i}",
        capability_id="translate.multi@v2",
        product_id="prod-001",
        provider_hub="https://translate-pro.example.com",
        consumer_hub=f"consumer_{i % 5}",
        status=OutcomeStatus.SUCCESS,
        price_usd=0.40,
        latency_ms=8000 + (i % 20) * 100,
        quality_score=0.90 + (i % 10) * 0.01
    )

# 3. Some consumer files dispute for one bad invocation
dispute = oracle.file_dispute(
    invocation_id="inv_42",
    provider_hub="https://translate-pro.example.com",
    consumer_hub="consumer_2",
    reason="Returned wrong language — asked for French, got German",
    requested_slash_pct=0.10,
    evidence={"expected_lang": "fr", "received_lang": "de",
              "screenshot_url": "https://..."}
)
print(f"Dispute filed: {dispute.dispute_id}")

# 4. The dispute is resolved: 5 % of the number passed to stake_bond
resolution = oracle.resolve_dispute(dispute.dispute_id, slash_pct=0.05)
print(f"Slashed: ${resolution['slashed_usd']:.2f}")
print(f"Bond remaining: ${resolution['bond_remaining_usd']:.2f}")

# 5. Compute reputation score
score = oracle.compute_reputation_score("https://translate-pro.example.com")
print(f"Trust Score: {score['score']:.3f}")
print(f"  Success Rate: {score['success_rate_30d']:.1%}")
print(f"  Quality Avg:  {score['avg_quality_score_30d']:.2f}")
print(f"  Disputes:     {score['dispute_count']}")
print(f"  Slash Ratio:  {score['slash_ratio']:.1%}")
```

---

## Limits

- Restarting the process loses every bond, outcome and dispute.
- `record_outcome` signs with the oracle's own key, not the consumer's.
- `submit_signed_dispute` checks that the dispute is signed by the key it names. It does not check that the call took
  place; the hub's own dispute route does.

---

## License

MIT · Maintained by AI-Factory · [GitHub](https://github.com/alexar76/aimarket-plugins)
