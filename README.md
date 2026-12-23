# Automated Cryptocurrency Trading Information System

**Educational & Architectural Framework** — Not financial advice. Use at your own risk. No live trading execution included.

This repository provides a modular architecture for building **automated cryptocurrency trading information systems**. It focuses on:

- Information collection and signal generation (technical + multi-factor)
- Cybersecurity and data security architecture (zero-trust principles)
- Risk-managed strategy outlines per asset class
- Paper-trading / simulation-ready components with mandatory RiskGate

## Architecture Overview

```
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Data Layer    │──▶│  Signal Layer  │──▶│   Risk Gate     │
│ (Market, On-   │    │ (Technical,  │    │ (Limits,      │
│ chain, News)   │    │ Sentiment,   │    │ Sizing, Kill   │
│                 │    │ ML)          │    │ Switch)       │
└──────────────┘    └──────────────┘    └──────────────┘
                                                     │
                                                     ▼
                                            ┌──────────────┐
                                            │  Execution    │
                                            │ (Paper /     │
                                            │  Simulated)  │
                                            └──────────────┘
```

### Core Principles
1. **Separation of concerns**: Signals never directly execute orders.
2. **Risk gate is mandatory** and deterministic.
3. **Least privilege**: API keys (if used) have trade-only, no withdrawal permissions.
4. **Auditability**: Every decision is logged.
5. **Kill switches** at multiple levels.
6. **Zero-trust** for secrets, data feeds, and strategy outputs.

## Asset Class Strategies

| Asset Class          | Primary Strategies                  | Key Risks                  | Notes                          |
|----------------------|-------------------------------------|----------------------------|--------------------------------|
| Spot                | Trend following, Mean reversion, DCA | Volatility, Liquidity     | Simplest to start              |
| Perpetual Futures   | Funding rate arb, Momentum, Basis   | Leverage, Funding, Liquidation | Requires strong risk controls |
| Options             | Volatility selling, Directional     | Time decay, Greeks        | Advanced                       |
| DeFi / Yield        | Liquidity provision, Farming        | Smart contract, Impermanent loss | On-chain monitoring needed    |
| Stablecoins / Cash  | Yield optimization, Arbitrage       | Depeg risk                | Capital preservation focus     |

Detailed strategy outlines are in `docs/strategies/`.

## Security & Data Architecture

See `docs/security-architecture.md` for:
- Threat model
- API key management & secrets
- Network security
- Data integrity and privacy
- Monitoring and incident response

## Getting Started

```bash
git clone https://github.com/kkzee92/automated-crypto-trading-architecture.git
cd automated-crypto-trading-architecture
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m main
```

**Disclaimer**: This is an educational project. Cryptocurrency trading involves substantial risk of loss. Past performance is not indicative of future results. Always do your own research and consider consulting a financial advisor. No live order execution is implemented.

## License
MIT
