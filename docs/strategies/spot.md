# Spot Trading Strategies (Enhanced)

## Trend Following
- Indicators: EMA crossover (20/50 or 50/200), ADX > 25 for trend strength, volume confirmation.
- Entry: EMA fast crosses above slow + higher highs + volume > 1.2× average.
- Exit: Opposite crossover, trailing ATR stop (e.g., 2× ATR), or fixed risk-reward 1:2.
- Position sizing: ≤ 1–2% of portfolio equity per trade.

## Mean Reversion
- Indicators: RSI(14) < 30 / > 70, Bollinger Band %B extremes, volume dry-up then spike.
- Entry: Extreme RSI or band touch with reversal candle and volume confirmation.
- Exit: Return to mean (mid-band or RSI 50) or fixed stop.
- Avoid in strong trending regimes (use ADX or EMA slope filter).

## Dollar-Cost Averaging (DCA)
- Systematic purchases at fixed intervals or price levels.
- Reduces timing risk; suitable for long-term accumulation of high-conviction assets.
- Can be combined with volatility-adjusted size (buy more when IV or ATR is elevated).

## Multi-Factor Adaptive
- Combine trend + momentum + volume + volatility regime.
- Dynamic thresholds: tighten RSI bands in low-volatility regimes, widen in high-volatility.
- Liquidity filter: skip if 24h volume < threshold.

**Risk Controls**: Hard stop-loss, maximum daily loss (e.g., 5%), correlation limits across assets, kill switch on feed anomalies.
