import pandas as pd
import numpy as np


def summary_statistics(returns):

    stats = pd.DataFrame(index=returns.columns)

    stats["Mean Monthly Return"] = returns.mean()
    stats["Monthly Volatility"] = returns.std()

    stats["Annualized Return"] = (1 + returns.mean()) ** 12 - 1
    stats["Annualized Volatility"] = returns.std() * np.sqrt(12)

    stats["Maximum Monthly Return"] = returns.max()
    stats["Minimum Monthly Return"] = returns.min()

    return stats.round(4)