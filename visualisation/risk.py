import pandas as pd
import numpy as np

def portfolio_weights(
    weights,
    asset_names
):
    """
    Return portfolio weights as a DataFrame.
    """

    allocation = pd.DataFrame({
        "Asset": asset_names,
        "Weight": weights
    })

    allocation = allocation.sort_values(
        "Weight",
        ascending=False
    )

    allocation["Weight (%)"] = allocation["Weight"] * 100

    return allocation

def portfolio_risk_contribution(
    weights,
    covariance_matrix
):
    """
    Calculate each asset's contribution to portfolio volatility.
    """

    portfolio_vol = np.sqrt(
        weights.T @ covariance_matrix @ weights
    )

    marginal_contribution = (
        covariance_matrix @ weights
    ) / portfolio_vol

    contribution = (
        weights * marginal_contribution
    )

    return contribution

def effective_number_of_holdings(
    weights
):
    """
    Effective number of holdings.
    """

    return 1 / np.sum(weights ** 2)

def herfindahl_index(
    weights
):
    """
    Portfolio concentration index.
    """

    return np.sum(weights ** 2)

def concentration_ratio(
    weights
):
    """
    Largest portfolio weight.
    """

    return np.max(weights)