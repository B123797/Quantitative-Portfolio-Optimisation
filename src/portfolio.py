import numpy as np

def portfolio_return(weights, expected_returns):
    """
    Calculate expected portfolio return.
    """
    return np.dot(weights, expected_returns)

def portfolio_volatility(weights, covariance_matrix):
    """
    Calculate portfolio volatility.
    """
    return np.sqrt(
        weights.T @ covariance_matrix @ weights
    )
