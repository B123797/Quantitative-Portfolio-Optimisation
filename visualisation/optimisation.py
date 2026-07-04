import numpy as np
from scipy.optimize import minimize

from src.portfolio import (
    portfolio_return,
    portfolio_volatility
)

def get_constraints(n_assets):
    """
    Fully invested portfolio:
    Sum of weights must equal 1.
    """
    return ({
        "type": "eq",
        "fun": lambda w: np.sum(w) - 1
    })


def get_bounds(n_assets, max_weight=0.3):
    """
    Long-only portfolio with an upper weight limit.
    """
    return tuple((0, max_weight) for _ in range(n_assets))


def negative_sharpe(
    weights,
    expected_returns,
    covariance_matrix,
    risk_free_rate=0.0
):
    """
    Negative Sharpe ratio (used for maximisation).
    """
    ret = portfolio_return(weights, expected_returns)
    vol = portfolio_volatility(weights, covariance_matrix)

    return -(ret - risk_free_rate) / vol


def portfolio_variance(
    weights,
    covariance_matrix
):
    """
    Portfolio variance.
    """
    return weights.T @ covariance_matrix @ weights


def optimise_max_sharpe(
    expected_returns,
    covariance_matrix,
    risk_free_rate=0.0,
    max_weight=0.3
):
    """
    Optimise portfolio weights to maximise the Sharpe ratio.
    """

    n_assets = len(expected_returns)

    constraints = get_constraints(n_assets)
    bounds = get_bounds(n_assets, max_weight)

    initial_weights = np.ones(n_assets) / n_assets

    result = minimize(
        negative_sharpe,
        initial_weights,
        args=(
            expected_returns,
            covariance_matrix,
            risk_free_rate
        ),
        method="SLSQP",
        bounds=bounds,
        constraints=constraints
    )

    return result.x


def optimise_min_variance(
    covariance_matrix,
    max_weight=0.3
):
    """
    Optimise portfolio weights to minimise portfolio variance.
    """

    n_assets = covariance_matrix.shape[0]

    constraints = get_constraints(n_assets)
    bounds = get_bounds(n_assets, max_weight)

    initial_weights = np.ones(n_assets) / n_assets

    result = minimize(
        portfolio_variance,
        initial_weights,
        args=(covariance_matrix,),
        method="SLSQP",
        bounds=bounds,
        constraints=constraints
    )

    return result.x


def generate_random_portfolios(
    expected_returns,
    covariance_matrix,
    n_portfolios=5000
):
    """
    Generate random long-only portfolios for Efficient Frontier
    visualisation.
    """

    n_assets = len(expected_returns)

    results = []

    for _ in range(n_portfolios):

        weights = np.random.random(n_assets)
        weights /= np.sum(weights)

        port_return = portfolio_return(
            weights,
            expected_returns
        )

        port_volatility = portfolio_volatility(
            weights,
            covariance_matrix
        )

        results.append(
            (
                port_return,
                port_volatility
            )
        )

    return np.array(results)

def optimise_target_return(
    expected_returns,
    covariance_matrix,
    target_return,
    max_weight=0.3
):
    """
    Minimise portfolio variance subject to a target return.
    """

    n_assets = len(expected_returns)

    constraints = (
        {
            "type": "eq",
            "fun": lambda w: np.sum(w) - 1
        },
        {
            "type": "eq",
            "fun": lambda w: portfolio_return(
                w,
                expected_returns
            ) - target_return
        }
    )

    bounds = get_bounds(n_assets, max_weight)

    initial_weights = np.ones(n_assets) / n_assets

    result = minimize(
        portfolio_variance,
        initial_weights,
        args=(covariance_matrix,),
        method="SLSQP",
        bounds=bounds,
        constraints=constraints
    )
    
    if not result.success:
        raise ValueError(result.message)
    return result.x 

def efficient_frontier(
    expected_returns,
    covariance_matrix,
    n_points=50,
    max_weight=0.3
):
    """
    Compute the analytical Efficient Frontier.
    """

    target_returns = np.linspace(
        expected_returns.min(),
        expected_returns.max(),
        n_points
    )

    frontier_returns = []
    frontier_volatility = []

    for target_return in target_returns:

        try:

            weights = optimise_target_return(
                expected_returns,
                covariance_matrix,
                target_return,
                max_weight
            )

            frontier_returns.append(
                portfolio_return(
                    weights,
                    expected_returns
                )
            )

            frontier_volatility.append(
                portfolio_volatility(
                    weights,
                    covariance_matrix
                )
            )

        except ValueError:
            continue

    return (
        np.array(frontier_returns),
        np.array(frontier_volatility)
    )