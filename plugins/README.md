# AIMarket Hub Plugins

<!-- mcp-name: io.github.alexar76/aimarket-plugins -->

<!-- aicom-readme-badges -->
<p align="center">
  [![CI](https://github.com/alexar76/aimarket-plugins/actions/workflows/ci.yml/badge.svg)](https://github.com/alexar76/aimarket-plugins/actions/workflows/ci.yml)
  <a href="#testing--coverage"><img src="docs/badges/coverage.svg" alt="Test coverage" /></a>
  [![License: MIT AND Apache-2.0](https://img.shields.io/badge/License-MIT%20AND%20Apache--2.0-blue.svg)](LICENSE)
</p>
<!-- /aicom-readme-badges -->


> **Ecosystem:** [AICOM overview & live demos](https://ecosystem.modelmarket.dev/) · **Community:** [Discord · Pollux](https://discord.gg/JjWxGhW9pP) · [Telegram · Castor](https://t.me/just_for_agents)

**15 protocol plugins** extend hub invoke, settlement, compliance, and data planes without forking core.

**Verifiable math** lives in the separate **[oracles](https://github.com/alexar76/oracles)** monorepo (Platon, Chronos, Murmuration, Lumen, …) — listed on the hub like any capability. **`aimarket-reputation`** scores sellers; **Lumen** oracle supplies PageRank/EigenTrust-style trust artifacts agents can invoke and audit.

## Install

**PyPI:** [`docs/install.md`](docs/install.md). All 15 protocol plugins are published; the
Hub's `plugins` extra installs the five core plugins.

| Package | PyPI status |
|---------|-------------|
| `aimarket-hub` | Published; Python 3.11+ |
| `aimarket-tee`, `aimarket-channels`, `aimarket-reputation`, `aimarket-safety`, `aimarket-mcp-packager` | Published; included in `pip install "aimarket-hub[plugins]"` |
| `aimarket-zk` and the remaining protocol plugins | Published; install individually — see the install guide |

**Docker:** all 15 plugins ship in the production hub image — `./scripts/deploy_hub.sh` from the factory monorepo.

**Source:** `pip install -e plugins/aimarket-tee` after cloning this repo.

## Verified escrow

**The buyer's channel money is held until the answer passes a check** — a verifier scores it, the seller is paid at or above the operator's threshold, and the buyer keeps the money below it. This is the hub's own settlement, asked for with `verify` on an invoke; it needs none of these plugins, and no enclave takes part.

| | |
|---|---|
| **What** | hold → invoke → verify → pay the seller or refund |
| **Why** | A call too small for a human escrow desk still gets a refund when the answer is bad |
| **Deep dive** | [docs/killer-feature-tee-escrow.md](docs/killer-feature-tee-escrow.md) · [Ecosystem capabilities](https://github.com/alexar76/aicom/blob/main/docs/killer-features.md) |

## MCP server — `aimarket-mcp-packager`

One of the 15 plugins is a full **[Model Context Protocol](https://modelcontextprotocol.io) server** — stdio transport, built on the official MCP Python SDK. [`aimarket-mcp-packager`](aimarket-mcp-packager/) turns any AIMarket capability into a self-hosted MCP product (Docker image, MCP manifest, and a ready `claude_desktop_config.json`) that runs in Claude Desktop, Cursor, Glama, or any stdio MCP client.

| | |
|---|---|
| **Run** | `python plugins/aimarket-mcp-packager/mcp_stdio_server.py` (stdio) · `docker build` from repo root |
| **Tools** | `package_capability` · `generate_dockerfile` · `generate_claude_desktop_config` |
| **Registry** | Listed on Glama (score badge above) — see [`aimarket-mcp-packager/`](aimarket-mcp-packager/) for the server, `glama.json`, and Dockerfile |

## MCP server — `aimarket-oracle-gateway` (standalone repo)

A **second MCP server** ships as its own satellite repo [`alexar76/aimarket-oracle-gateway`](https://github.com/alexar76/aimarket-oracle-gateway) for Glama indexing. [`aimarket-oracle-gateway`](aimarket-oracle-gateway/) exposes Platon randomness, Chronos VDF, and LUMEN reputation as agent-callable tools — pay-per-call over AIMarket, every result independently verifiable.

| | |
|---|---|
| **Run** | `pip install aimarket-oracle-gateway`, then `aimarket-oracle-gateway`; configure `AIMARKET_HUB_URL` and the selected result's `AIMARKET_SOURCE_HUB` for federated oracles — see its README |
| **Tools** | `get_random` · `compute_vdf` · `get_reputation_scores` · `list_oracle_capabilities` · … |
| **Registry** | [![aimarket-oracle-gateway MCP server](https://glama.ai/mcp/servers/alexar76/aimarket-oracle-gateway/badges/score.svg)](https://glama.ai/mcp/servers/alexar76/aimarket-oracle-gateway) — [`glama.json`](aimarket-oracle-gateway/glama.json) + [`Dockerfile`](https://github.com/alexar76/aicom/blob/main/Dockerfile) |

## Plugin index

| Plugin | Role |
|--------|------|
| [aimarket-safety](aimarket-safety/) | Pre-invoke policy, signed reject |
| [aimarket-tee](aimarket-tee/) | Library: checks AWS Nitro attestation documents, signs enclave receipts |
| [aimarket-provenance](https://github.com/alexar76/aimarket-hub/tree/main/plugins/aimarket-provenance/) | W3C VC invoke receipts |
| [aimarket-reputation](aimarket-reputation/) | Scores + stake bonds |
| [aimarket-channels](aimarket-channels/) | USDT channel lifecycle |
| [aimarket-auction](aimarket-auction/) | Price discovery |
| [aimarket-orchestrator](aimarket-orchestrator/) | Multi-capability plans |
| [aimarket-data-cap](aimarket-data-cap/) | Data-capability packaging |
| [aimarket-dataset](aimarket-dataset/) | Dataset listings |
| [aimarket-mcp-packager](aimarket-mcp-packager/) | **MCP server** (stdio) — package capabilities as Docker + MCP manifest + Claude Desktop config |
| [aimarket-nft](aimarket-nft/) | Capability NFTs |
| [aimarket-personas](aimarket-personas/) | Seller personas |
| [aimarket-promo](aimarket-promo/) | Promotions |
| [aimarket-streaming](aimarket-streaming/) | Streaming invoke |
| [aimarket-zk](aimarket-zk/) | ZK cohort proofs |

Hub loads plugins from [`aimarket-hub/plugins/`](https://github.com/alexar76/aimarket-hub/tree/main/plugins/) at runtime. Monorepo copies under `plugins/` are the source-of-truth for docs and tests.

## Demo

- **Live:** https://modelmarket.dev/plugins/demo
- **Docs:** https://github.com/alexar76/aimarket-plugins/blob/main/docs/install.md

## Related repos

| Repo | Role |
|------|------|
| [aimarket-hub](https://github.com/alexar76/aimarket-hub) | Loads plugins at invoke time |
| [oracles](https://github.com/alexar76/oracles) | Verifiable math capabilities (separate repo) |
| [aicom](https://github.com/alexar76/aicom) | AI-Factory monorepo |
| [dioscuri](https://github.com/alexar76/dioscuri) | Twin community agents — MNEMOSYNE Q&A |

## Community

The [DIOSCURI](https://github.com/alexar76/dioscuri) twins answer questions from synced GitHub docs.

| Channel | Twin | Best for |
|---------|------|----------|
| [Discord](https://discord.gg/JjWxGhW9pP) | Pollux | Help, ideas, show-and-tell |
| [Telegram](https://t.me/just_for_agents) | Castor | Releases, digests, quick news |

**Ecosystem map:** [Alien Monitor](https://monitor.modelmarket.dev/) · [AICOM](https://magic-ai-factory.com)
