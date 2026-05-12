# Fliprr Core 

> Trenches AI for Solana low-caps. The feed learns your taste.

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)]()
[![Network](https://img.shields.io/badge/network-Solana-blueviolet.svg)]()

Fliprr is a swipe-based token discovery platform tailored for Solana low-caps. It replaces dense charting terminals with a high-speed, dopamine-driven interface powered by a personalized AI Taste Profile.

</div>

## Quick Start

```bash
# Clone the core repository
git clone https://github.com/fliprrfun/fliprr-core.git
cd fliprr-core

# Install dependencies for utility scripts
pip install -r requirements.txt

# Run the local taste engine simulator
python scripts/taste_engine.py --profile degen
```

## What is Fliprr?

Solana produces over 30,000 new tokens daily. Existing terminals provide the same raw firehose to every user. Fliprr curates this chaos. 

| Feature | Description |
|---------|-------------|
| **Swipe UI** | Four simple actions: Pass (←), Like (♥), Flip In (→), Super-flip (↑). |
| **Taste AI** | Every action trains your personalized algorithm. |
| **Fast Execution** | Jupiter-routed transactions batched every 5 seconds. |
| **Mute Ruggers** | Swiping left permanently mutes that developer's future launches. |

## Tier System

Hold $FLIPRR to unlock protocol advantages.

| Tier | Requirement | Perks |
|------|-------------|-------|
| Casual | 0% | Basic swipe feed, 5 super-flips/day. |
| Flipper | ≥ 1% | 25 super-flips/day, 30% fee discount, Top 10% alpha. |
| Whale | ≥ 2% | Unlimited super-flips, 60% fee discount, cross-wallet sync. |
| Legend | ≥ 5% | Zero fees, automated AI alpha agent, governance. |

## Architecture Overview

```text
+-------------------+       +--------------------+       +-------------------+
|                   |       |                    |       |                   |
|   Mobile PWA      +------->   Edge API         +------->   Managed DB      |
|   (Next.js)       |       |   (Serverless)     |       |   (Taste Profiles)|
|                   |       |                    |       |                   |
+--------+----------+       +---------+----------+       +-------------------+
         |                            |
         |                            |
         v                            v
+--------+----------+       +---------+----------+
|                   |       |                    |
|   Wallet Rail     |       |   Solana Mainnet   |
|   (Phantom)       +------->   (Jupiter Swap)   |
|                   |       |                    |
+-------------------+       +--------------------+
```

## Documentation

- [System Design](./SYSTEM_DESIGN.md)
- [Protocol Manifest](../fliprr-docs/PROTOCOL_MANIFEST.md)
- [Threat Model](../fliprr-docs/THREAT_MODEL.md)

## License

MIT License.

<sub>Disclaimer: Fliprr is a discovery and utility platform. Cryptocurrency trading involves substantial risk. Trade responsibly.</sub>
