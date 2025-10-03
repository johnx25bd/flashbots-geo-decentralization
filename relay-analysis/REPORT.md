# Ethereum Relay Geographic Analysis

**Data Source:** relayscan.io
**Snapshot Date:** October 2, 2025 19:15 UTC
**Time Period:** 7 days

## Key Findings

- **79.3%** of relay traffic flows through just 3 cities:
  - San Francisco: 39.8% (3 relays)
  - London: 26.8% (1 relays)
  - Paris: 12.8% (1 relays)

- **95.7%** of relay traffic runs on just 2 infrastructure providers:
  - AWS: 55.9% (5 relays)
  - Cloudflare: 39.8% (3 relays)

- **100%** of relay traffic originates from Atlantic corridor:
  - United States: 44.5%
  - Europe (UK/FR/DE): 55.5%

- **Zero relays** in Asia, South America, Africa, or Oceania

## Detailed Breakdown

### By City

| City | Relays | Payloads | % of Total |
|------|--------|----------|------------|
| San Francisco | 3 | 27,253 | 39.8% |
| London | 1 | 18,329 | 26.8% |
| Paris | 1 | 8,743 | 12.8% |
| Frankfurt am Main | 2 | 7,979 | 11.6% |
| Seattle | 1 | 3,216 | 4.7% |
| Bexley | 1 | 2,945 | 4.3% |

### By Country

| Country | Relays | Payloads | % of Total |
|---------|--------|----------|------------|
| US | 4 | 30,469 | 44.5% |
| GB | 2 | 21,274 | 31.1% |
| FR | 1 | 8,743 | 12.8% |
| DE | 2 | 7,979 | 11.6% |

### By Infrastructure Provider

| Provider | Relays | Payloads | % of Total |
|----------|--------|----------|------------|
| AWS | 5 | 38,267 | 55.9% |
| Cloudflare | 3 | 27,253 | 39.8% |
| OVH SAS | 1 | 2,945 | 4.3% |

### Individual Relays

| Relay | Location | Provider | Payloads | % |
|-------|----------|----------|----------|---|
| relay.ultrasound.money | San Francisco, US | Cloudflare | 24,544 | 35.9% |
| bloxroute.max-profit.blxrbdn.com | London, GB | AWS | 18,329 | 26.8% |
| bloxroute.regulated.blxrbdn.com | Paris, FR | AWS | 8,743 | 12.8% |
| titanrelay.xyz | Frankfurt am Main, DE | AWS | 6,922 | 10.1% |
| agnostic-relay.net | Seattle, US | AWS | 3,216 | 4.7% |
| aestus.live | Bexley, GB | OVH SAS | 2,945 | 4.3% |
| boost-relay.flashbots.net | San Francisco, US | Cloudflare | 2,678 | 3.9% |
| relay.ethgas.com | Frankfurt am Main, DE | AWS | 1,057 | 1.5% |
| relay.btcs.com | San Francisco, US | Cloudflare | 31 | 0.1% |

## Geographic Context

This analysis demonstrates extreme geographic concentration in Ethereum's relay infrastructure.
As shown in recent agent-based modeling research (Yang et al., 2025), relay operators have
significant influence in shaping network structure through their geographic placement decisions.

The current distribution shows:
- Complete absence of relays outside the Atlantic corridor
- High concentration in major tech hubs (SF, London)
- Dependence on a small number of infrastructure providers

This creates potential vulnerabilities related to:
- Single points of infrastructure failure
- Regulatory/jurisdictional concentration
- Structural latency disadvantages for validators in other regions