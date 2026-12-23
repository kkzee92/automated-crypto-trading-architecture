# Perpetual Futures Strategies

## Funding Rate Arbitrage
- Monitor funding rates across exchanges
- Long spot + short perp (or vice versa) when funding is extreme
- Requires careful management of basis risk and liquidation risk

## Momentum / Trend
- Similar to spot but with leverage (start with low leverage, e.g., 1–3x)
- Strict liquidation buffers and stop-losses

## Key Risks
- Funding rate flips
- Exchange downtime or liquidation cascades
- Slippage during volatility

**Mandatory**: Position size adjusted for leverage; auto-deleverage awareness; kill switch on funding anomalies.
