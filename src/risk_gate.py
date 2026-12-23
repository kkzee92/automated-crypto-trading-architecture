"""Risk Gate: Deterministic checks before any action (educational)."""
from dataclasses import dataclass
from typing import Optional

@dataclass
class ProposedTrade:
    symbol: str
    side: str  # "buy" or "sell"
    size: float
    price: Optional[float] = None

@dataclass
class PortfolioState:
    equity: float
    open_positions: dict
    daily_pnl: float

class RiskGate:
    def __init__(
        self,
        max_position_pct: float = 0.02,
        max_daily_loss_pct: float = 0.05,
        max_leverage: float = 1.0,
    ):
        self.max_position_pct = max_position_pct
        self.max_daily_loss_pct = max_daily_loss_pct
        self.max_leverage = max_leverage

    def evaluate(
        self, trade: ProposedTrade, portfolio: PortfolioState
    ) -> tuple[bool, str]:
        """
        Returns (approved: bool, reason: str)
        """
        # Daily loss check
        if portfolio.daily_pnl < -abs(portfolio.equity * self.max_daily_loss_pct):
            return False, "Daily loss limit breached"

        # Position size check
        notional = trade.size * (trade.price or 0)
        if notional > portfolio.equity * self.max_position_pct:
            return False, "Position size exceeds limit"

        # Leverage check (simplified)
        if self.max_leverage <= 1.0 and trade.side in ("buy", "sell"):
            # Additional checks for futures would go here
            pass

        return True, "Approved"

# Example
if __name__ == "__main__":
    gate = RiskGate()
    trade = ProposedTrade("BTC/USDT", "buy", 0.01, 60000)
    portfolio = PortfolioState(equity=10000, open_positions={}, daily_pnl=-100)
    approved, reason = gate.evaluate(trade, portfolio)
    print(approved, reason)
