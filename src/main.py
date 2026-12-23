"""Orchestration entry point for the educational automated trading information system.

Demonstrates data → signal → risk-gate flow in paper / simulation mode.
No live order placement.
"""
import logging
from typing import Dict, Any

from data_layer import MarketDataClient
from signal_layer import SignalGenerator
from risk_gate import RiskGate, ProposedTrade, PortfolioState

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def run_demo(symbol: str = "BTC/USDT", equity: float = 10000.0):
    logger.info("Starting educational demo (paper / read-only)")

    # Data
    client = MarketDataClient(sandbox=True)
    try:
        ohlcv = client.fetch_ohlcv(symbol, timeframe="1h", limit=100)
        ticker = client.fetch_ticker(symbol)
    except Exception as e:
        logger.warning(f"Market data fetch failed (expected in offline/demo): {e}")
        # Synthetic fallback
        ohlcv = [[i, 60000 + i*10, 60100, 59900, 60000 + i*5, 100 + i] for i in range(100)]
        ticker = {"last": ohlcv[-1][4]}

    market_data = {"ohlcv": ohlcv, "symbol": symbol, "ticker": ticker}

    # Signal
    sig_gen = SignalGenerator()
    signal = sig_gen.generate(market_data)
    logger.info(f"Signal: {signal}")

    # Risk gate
    gate = RiskGate()
    portfolio = PortfolioState(equity=equity, daily_pnl=0.0)
    if signal["action"] in ("buy", "sell") and signal["confidence"] > 0.3:
        trade = ProposedTrade(
            symbol=symbol,
            side=signal["action"],
            size=equity * signal["size_suggestion"] / (ticker.get("last") or 60000),
            price=ticker.get("last"),
            asset_class="spot",
        )
        approved, reason = gate.evaluate(trade, portfolio)
        logger.info(f"RiskGate: approved={approved}, reason={reason}")
        if approved:
            logger.info("Paper trade would be recorded here (no live execution)")
    else:
        logger.info("No actionable signal or low confidence")

    logger.info("Demo complete. See docs/ for strategy and security details.")

if __name__ == "__main__":
    run_demo()
