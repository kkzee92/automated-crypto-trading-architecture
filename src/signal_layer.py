"""Signal Layer: Modular technical and adaptive signal generation (educational).

Supports basic trend, mean-reversion, and multi-factor signals.
All signals are suggestions only — must pass RiskGate before any action.
"""
from typing import Dict, Any, List
import numpy as np

class SignalGenerator:
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.rsi_period = self.config.get("rsi_period", 14)
        self.ema_fast = self.config.get("ema_fast", 20)
        self.ema_slow = self.config.get("ema_slow", 50)

    def _rsi(self, closes: List[float], period: int = 14) -> float:
        if len(closes) < period + 1:
            return 50.0
        deltas = np.diff(closes[-period-1:])
        gains = np.where(deltas > 0, deltas, 0)
        losses = np.where(deltas < 0, -deltas, 0)
        avg_gain = np.mean(gains) if np.any(gains) else 0
        avg_loss = np.mean(losses) if np.any(losses) else 1e-8
        rs = avg_gain / avg_loss
        return 100 - (100 / (1 + rs))

    def _ema(self, closes: List[float], period: int) -> float:
        if len(closes) < period:
            return closes[-1] if closes else 0.0
        k = 2 / (period + 1)
        ema = closes[0]
        for price in closes[1:]:
            ema = price * k + ema * (1 - k)
        return ema

    def generate(self, market_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate a signal from OHLCV data.

        Expected market_data keys: 'ohlcv' (list of [ts, o, h, l, c, v]), 'symbol'
        """
        ohlcv = market_data.get("ohlcv", [])
        if len(ohlcv) < 50:
            return {
                "action": "hold",
                "confidence": 0.0,
                "size_suggestion": 0.0,
                "reason": "Insufficient data"
            }

        closes = [c[4] for c in ohlcv]
        volumes = [c[5] for c in ohlcv]
        rsi = self._rsi(closes, self.rsi_period)
        ema_fast = self._ema(closes, self.ema_fast)
        ema_slow = self._ema(closes, self.ema_slow)
        last_close = closes[-1]
        avg_vol = np.mean(volumes[-20:]) if len(volumes) >= 20 else np.mean(volumes)

        # Multi-factor logic
        trend_up = ema_fast > ema_slow and last_close > ema_fast
        trend_down = ema_fast < ema_slow and last_close < ema_fast
        oversold = rsi < 30
        overbought = rsi > 70
        volume_confirm = volumes[-1] > avg_vol * 1.2

        if trend_up and volume_confirm and not overbought:
            return {
                "action": "buy",
                "confidence": 0.65,
                "size_suggestion": 0.01,  # fraction of equity suggestion
                "reason": f"Trend up (EMA {self.ema_fast}/{self.ema_slow}), RSI={rsi:.1f}, volume confirm"
            }
        elif trend_down and volume_confirm and not oversold:
            return {
                "action": "sell",
                "confidence": 0.65,
                "size_suggestion": 0.01,
                "reason": f"Trend down, RSI={rsi:.1f}, volume confirm"
            }
        elif oversold and not trend_down:
            return {
                "action": "buy",
                "confidence": 0.45,
                "size_suggestion": 0.005,
                "reason": f"Mean reversion: RSI oversold ({rsi:.1f})"
            }
        elif overbought and not trend_up:
            return {
                "action": "sell",
                "confidence": 0.45,
                "size_suggestion": 0.005,
                "reason": f"Mean reversion: RSI overbought ({rsi:.1f})"
            }

        return {
            "action": "hold",
            "confidence": 0.2,
            "size_suggestion": 0.0,
            "reason": f"No clear signal (RSI={rsi:.1f}, EMA fast={ema_fast:.2f}, slow={ema_slow:.2f})"
        }
