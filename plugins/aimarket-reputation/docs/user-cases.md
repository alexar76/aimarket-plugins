# aimarket-reputation — User Cases

### Consumer

Compare trust scores before opening a payment channel

### Provider

See which confirmed disputes count against a hub

### Hub operator

Close a dispute as confirmed, rejected or withdrawn


## Cross-plugin workflows

| Combine with | Workflow |
|--------------|----------|
| `aimarket-channels` | Pre-fund session, run plugin features, settle once |
| `aimarket-safety` | Block unsafe calls before paid invoke |
| `aimarket-provenance` | Attach receipt to every successful invoke |
| `aimarket-reputation` | Weight search results by provider trust score |
