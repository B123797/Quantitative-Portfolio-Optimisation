import numpy as np

def annual_return(monthly_returns):

    return (1 + monthly_returns.mean())**12 - 1

def annual_volatility(monthly_returns):

    return monthly_returns.std() * np.sqrt(12)

def sharpe_ratio(
    monthly_returns,
    risk_free_rate=0
):

    excess_return = annual_return(monthly_returns) - risk_free_rate

    return excess_return / annual_volatility(monthly_returns)

def max_drawdown(monthly_returns):

    wealth = (1 + monthly_returns).cumprod()

    peak = wealth.cummax()

    drawdown = (wealth - peak) / peak

    return drawdown.min()

