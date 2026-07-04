import numpy as np

def rolling_volatility(
    returns,
    window=12
):
    """
    Calculate annualised rolling volatility.
    """

    return (
        returns
        .rolling(window)
        .std()
        * np.sqrt(12)
    )

def rolling_sharpe(
    returns,
    window=12,
    risk_free_rate=0.0
):
    """
    Calculate annualised rolling Sharpe ratio.
    """

    rolling_return = (
        returns
        .rolling(window)
        .mean()
        * 12
    )

    rolling_vol = (
        returns
        .rolling(window)
        .std()
        * np.sqrt(12)
    )

    return (
        rolling_return - risk_free_rate
    ) / rolling_vol

def drawdown(
    returns
):
    """
    Calculate portfolio drawdown.
    """

    wealth = (1 + returns).cumprod()

    peaks = wealth.cummax()

    return (
        wealth - peaks
    ) / peaks

