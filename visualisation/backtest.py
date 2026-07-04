import pandas as pd

def portfolio_returns(weights, returns):
    """
    Calculate monthly portfolio returns.
    """

    return returns @ weights

def cumulative_returns(portfolio_returns):

    return (1 + portfolio_returns).cumprod()

