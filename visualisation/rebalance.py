import numpy as np
import pandas as pd

from src.optimisation import (
    optimise_max_sharpe,
    optimise_min_variance
)

def rolling_rebalance(
    returns,
    strategy="max_sharpe",
    lookback=36,
    rebalance_freq=3,
    max_weight=0.3
):
    """
    Generic rolling rebalancing engine.
    """

    n_periods = len(returns)
    n_assets = returns.shape[1]

    weights_history = []
    portfolio_returns = []

    # initial weights
    weights = np.ones(n_assets) / n_assets

    for t in range(lookback, n_periods):

        # rebalance condition
        if (t - lookback) % rebalance_freq == 0:

            window = returns.iloc[t - lookback:t]

            expected_returns = window.mean() * 12
            covariance_matrix = window.cov() * 12

            if strategy == "max_sharpe":

                weights = optimise_max_sharpe(
                    expected_returns,
                    covariance_matrix,
                    max_weight=max_weight
                )

            elif strategy == "min_variance":

                weights = optimise_min_variance(
                    covariance_matrix,
                    max_weight=max_weight
                )

            elif strategy == "equal_weight":

                weights = np.ones(n_assets) / n_assets

            else:
                raise ValueError("Unknown strategy")

        period_return = np.dot(
            returns.iloc[t],
            weights
        )

        portfolio_returns.append(period_return)
        weights_history.append(weights.copy())

    return (
        pd.Series(portfolio_returns, index=returns.index[lookback:]),
        pd.DataFrame(weights_history, index=returns.index[lookback:])
    )

def compute_turnover(weights_history):
    """
    Compute portfolio turnover over time.

    turnover_t = sum |w_t - w_{t-1}|
    """

    weights = weights_history.values

    turnover = []

    for t in range(1, len(weights)):
        turnover_t = np.sum(
            np.abs(weights[t] - weights[t - 1])
        )
        turnover.append(turnover_t)

    return pd.Series(
        turnover,
        index=weights_history.index[1:]
    )