from src.backtest import (
    portfolio_returns,
    cumulative_returns
)

from src.metrics import (
    annual_return,
    annual_volatility,
    sharpe_ratio,
    max_drawdown
)

def evaluate_portfolio(
    weights,
    monthly_returns
):
    """
    Evaluate a portfolio using historical monthly returns.
    """

    monthly_portfolio_returns = portfolio_returns(
        weights,
        monthly_returns
    )

    growth = cumulative_returns(
        monthly_portfolio_returns
    )

    return {
        "monthly_returns": monthly_portfolio_returns,
        "growth": growth,
        "annual_return": annual_return(monthly_portfolio_returns),
        "annual_volatility": annual_volatility(monthly_portfolio_returns),
        "sharpe_ratio": sharpe_ratio(monthly_portfolio_returns),
        "max_drawdown": max_drawdown(monthly_portfolio_returns)
    }