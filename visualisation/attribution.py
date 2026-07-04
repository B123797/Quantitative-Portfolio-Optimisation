import pandas as pd
import statsmodels.api as sm

def capm_regression(
    portfolio_returns,
    benchmark_returns
):
    """
    CAPM regression.

    portfolio = alpha + beta * benchmark + error
    """

    data = pd.concat(
        [portfolio_returns, benchmark_returns],
        axis=1
    ).dropna()

    data.columns = [
        "portfolio",
        "benchmark"
    ]

    X = sm.add_constant(
        data["benchmark"]
    )

    y = data["portfolio"]

    model = sm.OLS(
        y,
        X
    ).fit()

    return model

def capm_summary(
    portfolio_returns,
    benchmark_returns
):

    model = capm_regression(
        portfolio_returns,
        benchmark_returns
    )

    return {
        "Alpha": model.params["const"],
        "Beta": model.params["benchmark"],
        "R-squared": model.rsquared
    }

def ff3_regression(
    portfolio_returns,
    factors
):
    """
    Fama-French three-factor regression.

    portfolio = alpha + beta1 * Mkt-RF + beta2 * SMB + beta3 * HML + error
    """
    data = pd.concat(
        [portfolio_returns, factors],
        axis=1
    ).dropna()

    data.columns = [
        "portfolio",
        "Mkt-RF",
        "SMB",
        "HML"
    ]

    X = sm.add_constant(
        data[["Mkt-RF", "SMB", "HML"]]
    )

    y = data["portfolio"]

    model = sm.OLS(
        y,
        X
    ).fit()

    return model

def ff3_summary(
    portfolio_returns,
    factors
):
    model = ff3_regression(
        portfolio_returns,
        factors
    )

    return {
        "Alpha": model.params["const"],
        "Market Beta": model.params["Mkt-RF"],
        "SMB": model.params["SMB"],
        "HML": model.params["HML"],
        "R-squared": model.rsquared
    }
