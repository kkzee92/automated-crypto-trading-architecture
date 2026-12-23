# Perpetual Futures Strategies (Enhanced)

## Funding Rate Arbitrage
- Monitor funding rates across exchanges (and spot-perp basis).
- When funding is extreme (e.g., > 0.1% per 8h), consider long spot + short perp (or vice versa).
- Requires careful management of basis risk, liquidation risk, and funding flip risk.
- Prefer low leverage (≤ 2×) and tight position limits.

## Momentum / Trend
- Similar to spot but with controlled leverage (start 1–3×).
- Strict liquidation buffers (maintain distance to liquidation price).
- Use ATR-based stops and trailing stops.

## Key Risks & Mandatory Controls
- Funding rate flips and negative funding cascades.
- Exchange downtime or liquidation cascades.
- Slippage during volatility.
- Auto-deleverage (ADL) events.
- **Mandatory**: Position size adjusted for leverage; auto-deleverage awareness; kill switch on funding anomalies or large basis moves; max leverage hard-coded in RiskGate.

Educational note: Futures amplify both gains and losses. Use paper trading extensively before any real capital.
