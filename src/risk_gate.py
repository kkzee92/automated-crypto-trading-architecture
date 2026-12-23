"""Risk Gate: Deterministic multi-layer checks (educational / paper-trading).

Enforces position limits, daily loss, leverage, correlation, and kill-switch conditions.
"""
from dataclasses import dataclass, field
from typing import Optional, Dict, Any

@dataclass
class ProposedTrade:
    symbol: str
    side: str  # "buy" or "sell"
    size: float  # base asset quantity
    price: Optional[float] = None
    leverage: float = 1.0
    asset_class: str = "spot"

@dataclass
class PortfolioState:
    equity: float
    open_positions: Dict[str, float] = field(default_factory=dict)
    daily_pnl: float = 0.0
    max_drawdown: float = 0.0
    correlated_exposure: float = 0.0  # rough BTC-beta exposure

class RiskGate:
    def __init__(
        self,
        max_position_pct: float = 0.02,
        max_daily_loss_pct: float = 0.05,
        max_leverage: float = 1.0,
        max_correlated_pct: float = 0.15,
        max_drawdown_pct: float = 0.15,
    ):
        self.max_position_pct = max_position_pct
        self.max_daily_loss_pct = max_daily_loss_pct
        self.max_leverage = max_leverage
        self.max_correlated_pct = max_correlated_pct
        self.max_drawdown_pct = max_drawdown_pct

    def evaluate(
        self, trade: ProposedTrade, portfolio: PortfolioState
    ) -> tuple[bool, str]:
        """Returns (approved: bool, reason: str)"""
        # Daily loss hard stop
        if portfolio.daily_pnl < -abs(portfolio.equity * self.max_daily_loss_pct):
            return False, "Daily loss limit breached — kill switch"

        # Max drawdown
        if portfolio.max_drawdown < -abs(portfolio.equity * self.max_drawdown_pct):
            return False, "Max drawdown limit breached"

        # Notional size
        notional = trade.size * (trade.price or 0.0)
        if notional > portfolio.equity * self.max_position_pct:
            return False, f"Position size exceeds {self.max_position_pct*100:.1f}% limit"

        # Leverage
        if trade.leverage > self.max_leverage:
            return False, f"Leverage {trade.leverage} exceeds max {self.max_leverage}"

        # Correlated exposure (simple proxy)
        if portfolio.correlated_exposure + notional > portfolio.equity * self.max_correlated_pct:
            return False, "Correlated exposure limit breached"

        # Asset-class specific
        if trade.asset_class == "futures" and trade.leverage > 3.0:
            return False, "Futures leverage too high for educational mode"

        return True, "Approved by RiskGate"

# Example usage
if __name__ == "__main__":
    gate = RiskGate()
    trade = ProposedTrade("BTC/USDT", "buy", 0.01, 60000, leverage=1.0, asset_class="spot")
    portfolio = PortfolioState(equity=10000, daily_pnl=-100)
    approved, reason = gate.evaluate(trade, portfolio)
    print(approved, reason)
