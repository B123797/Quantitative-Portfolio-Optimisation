import numpy as np
import pandas as pd

def apply_transaction_costs(
    portfolio_returns,
    turnover,
    cost_bps=10
):
    """
    Adjust returns for transaction costs.

    cost_bps = basis points (10 = 0.10%)
    """

    cost_rate = cost_bps / 10000  # convert to decimal

    # align lengths
    turnover = turnover.reindex(portfolio_returns.index, fill_value=0)

    net_returns = portfolio_returns - turnover * cost_rate

    return net_returns