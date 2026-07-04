# Multi-Asset Portfolio Optimisation and Risk Attribution


## Executive Summary

This project develops a complete multi-asset portfolio optimisation framework using Python. Three portfolio construction methods—Equal Weight, Maximum Sharpe Ratio and Minimum Variance—are implemented and evaluated through historical backtesting, rolling risk analysis, dynamic monthly rebalancing, transaction cost modelling and factor attribution using both CAPM and the Fama–French Three-Factor Model.

The project combines modern portfolio theory, quantitative risk management and empirical asset pricing into a modular research framework suitable for quantitative investment research.


## Research Objectives

* Construct diversified ETF portfolios.
* Compare optimisation approaches.
* Evaluate long-term performance.
* Analyse portfolio risk.
* Measure factor exposures.
* Test robustness under realistic transaction costs.


## Methodology

The project follows a modular quantitative investment research workflow, progressing from data collection to portfolio construction, risk evaluation, and factor attribution.

### 1. Data Collection and Preprocessing

Historical monthly adjusted closing prices were obtained from Yahoo Finance for a diversified universe of nine ETFs representing major global asset classes.

The sample spans **January 2015 to December 2025** and includes:

| ETF | Asset Class |
|------|-------------|
| SPY | US Equities |
| EFA | International Developed Equities |
| EEM | Emerging Markets |
| IEF | Intermediate-Term US Treasuries |
| TLT | Long-Term US Treasuries |
| LQD | Investment Grade Corporate Bonds |
| GLD | Gold |
| VNQ | US Real Estate (REITs) |
| SHY | Short-Term US Treasuries |

Monthly returns, expected returns, and the covariance matrix were computed as inputs for portfolio optimisation.

### 2. Portfolio Construction

Three portfolio allocation strategies were implemented:

- **Equal Weight Portfolio** – assigns identical weights to every asset as a benchmark.
- **Maximum Sharpe Portfolio** – maximises the expected Sharpe ratio using constrained mean-variance optimisation.
- **Minimum Variance Portfolio** – minimises portfolio volatility while satisfying practical investment constraints.

All optimisation problems were solved using **Sequential Least Squares Programming (SLSQP)** with:

- Fully invested portfolio (weights sum to one)
- Long-only constraint
- Maximum individual asset weight of **30%**

### 3. Portfolio Evaluation

Each strategy was evaluated using historical monthly backtesting.

Performance metrics include:

- Annualised Return
- Annualised Volatility
- Sharpe Ratio
- Maximum Drawdown
- Portfolio Growth

Rolling risk statistics were also calculated to examine performance stability over time.

### 4. Dynamic Rebalancing

To simulate realistic portfolio management, portfolios were rebalanced monthly using updated return estimates.

The analysis includes:

- Dynamic portfolio weights
- Portfolio turnover
- Rolling volatility
- Rolling Sharpe ratio
- Drawdown analysis

### 5. Transaction Cost Analysis

Portfolio turnover was used to estimate trading costs under realistic market assumptions.

Performance was evaluated under:

- 0 basis points
- 10 basis points
- 25 basis points

This allows assessment of strategy robustness after accounting for implementation costs.

### 6. Factor Attribution

Portfolio returns were analysed using two widely adopted asset pricing models:

- **Capital Asset Pricing Model (CAPM)**
- **Fama–French Three-Factor Model**

The regressions estimate:

- Alpha
- Market Beta
- SMB (Size Exposure)
- HML (Value Exposure)
- Coefficient of Determination (R²)

This provides insight into whether portfolio performance can be explained by common systematic risk factors or reflects additional manager skill.


## Results

### Portfolio Performance

The three portfolio construction approaches were evaluated using historical monthly backtesting from **January 2015 to December 2025**.

| Portfolio | Annual Return | Annual Volatility | Sharpe Ratio | Max Drawdown |
|-----------|--------------:|------------------:|-------------:|-------------:|
| Equal Weight | 5.91% | 8.68% | 0.68 | -21.16% |
| Maximum Sharpe | **8.71%** | 6.89% | **1.26** | **-12.95%** |
| Minimum Variance | 3.55% | **5.12%** | 0.69 | -14.48% |

**Key observations**

- The **Maximum Sharpe Portfolio** achieved the highest annual return and the strongest risk-adjusted performance.
- The **Minimum Variance Portfolio** delivered the lowest portfolio volatility while maintaining competitive drawdown protection.
- The **Equal Weight Portfolio** serves as a simple benchmark but exhibited the largest drawdown during market stress.

### Portfolio Growth

The cumulative wealth curves illustrate the long-term performance of each portfolio throughout the sample period.

<p align="center">
<img src="figures/portfolio_growth_comparison.png" width="800">
</p>

### Efficient Frontier

Monte Carlo simulation and analytical optimisation were combined to construct the Efficient Frontier.

<p align="center">
<img src="figures/efficient_frontier_comparison.png" width="800">
</p>

The Maximum Sharpe and Minimum Variance portfolios both lie on the efficient frontier, demonstrating that the optimisation procedures successfully identified efficient allocations.

### Rolling Risk Analysis

Rolling statistics were computed to evaluate the stability of portfolio risk through time.

#### Rolling Annualised Volatility

<p align="center">
<img src="figures/rolling_volatility_comparison.png" width="800">
</p>

#### Rolling Sharpe Ratio

<p align="center">
<img src="figures/rolling_sharpe_comparison.png" width="800">
</p>

#### Drawdown

<p align="center">
<img src="figures/rolling_drawdown_comparison.png" width="800">
</p>

These rolling metrics provide additional insight into the dynamic behaviour of each strategy beyond static summary statistics.

### Transaction Cost Analysis

Monthly rebalancing turnover was used to evaluate the effect of implementation costs.

Three scenarios were considered:

- 0 bps
- 10 bps
- 25 bps

| Strategy | Return (0bps) | Return (10bps) | Return (25bps) | Sharpe (0bps) | Sharpe (10bps) | Sharpe (25bps) |
|-----------|--------------:|---------------:|---------------:|--------------:|---------------:|---------------:|
| Maximum Sharpe | 8.33% | 8.25% | 8.13% | 1.18 | 1.17 | 1.15 |
| Minimum Variance | 4.68% | 4.64% | 4.58% | 0.78 | 0.78 | 0.77 |
| Equal Weight | 6.35% | 6.35% | 6.35% | 0.66 | 0.66 | 0.66 |

The results indicate that transaction costs have only a modest impact on portfolio performance because turnover remains relatively low throughout the sample period.

### Factor Attribution

Performance attribution was conducted using the Fama–French Three-Factor Model.

| Portfolio | Alpha | Market Beta | SMB | HML | R² |
|-----------|-------:|------------:|----:|----:|---:|
| Equal Weight | 0.000104 | 0.441 | -0.089 | -0.029 | 0.589 |
| Maximum Sharpe | **0.003267** | 0.334 | -0.155 | -0.034 | 0.521 |
| Minimum Variance | 0.000867 | **0.183** | -0.063 | -0.072 | 0.321 |

The Maximum Sharpe portfolio generated the highest estimated alpha while maintaining moderate market exposure, suggesting that a meaningful portion of its performance cannot be explained solely by common equity risk factors.


## Repository Structure

```text
Multi-Asset-Portfolio-Optimisation/
│
├── data/
│   ├── raw/                    # Raw market data
│   ├── processed/              # Processed datasets and summary tables
│   └── factors/                # Fama-French factor data
│
├── figures/                    # Generated figures for analysis
│   ├── portfolio_growth_comparison.png
│   ├── efficient_frontier.png
│   ├── rolling_volatility_comparison.png
│   ├── rolling_sharpe_comparison.png
│   ├── rolling_drawdown_comparison.png
│   ├── transaction_cost_impact_10bps.png
│   └── transaction_cost_impact_25bps.png
│
├── notebooks/
│   └── portfolio_optimisation.ipynb
│
├── src/
│   ├── analytics.py
│   ├── attribution.py
│   ├── backtest.py
│   ├── cost.py
│   ├── data_loader.py
│   ├── evaluation.py
│   ├── metrics.py
│   ├── optimisation.py
│   ├── portfolio.py
│   ├── rebalance.py
│   └── visualization.py
│
├── requirements.txt
├── LICENSE
└── README.md
```


## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/<repository-name>.git
cd <repository-name>
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```


## Usage

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```text
notebooks/portfolio_optimisation.ipynb
```

Run the notebook sequentially from **Phase 1** through **Phase 10**.

The notebook will:

- Download and preprocess market data
- Construct portfolio allocations
- Perform portfolio optimisation
- Generate efficient frontier analysis
- Evaluate portfolio performance
- Produce rolling risk analytics
- Simulate dynamic monthly rebalancing
- Analyse transaction cost sensitivity
- Estimate CAPM and Fama–French factor exposures
- Export figures and summary tables

Generated outputs are automatically saved in:

```text
figures/
```

and

```text
data/processed/
```


## Future Improvements

Potential extensions of this project include:

- Black-Litterman portfolio optimisation
- Risk parity portfolio construction
- CVaR (Conditional Value at Risk) optimisation
- Multi-factor portfolio optimisation
- Walk-forward optimisation and out-of-sample testing
- Alternative rebalancing frequencies
- Bayesian estimation of expected returns
- Machine learning-based return forecasting
- Interactive portfolio dashboard using Streamlit


## Technologies

- Python
- Pandas
- NumPy
- SciPy
- Statsmodels
- Matplotlib
- yfinance
- Jupyter Notebook


## Key Skills Demonstrated

- Quantitative Portfolio Management
- Modern Portfolio Theory
- Mean-Variance Optimisation
- Numerical Optimisation (SLSQP)
- Portfolio Backtesting
- Risk Analytics
- Dynamic Portfolio Rebalancing
- Transaction Cost Modelling
- CAPM Regression
- Fama–French Three-Factor Attribution
- Financial Data Analysis
- Python Software Development


## Author

**Bruce Qi**

M.A. in Statistics  
Columbia University

This project was developed as a quantitative finance research project to demonstrate practical applications of portfolio optimisation, empirical asset pricing, and risk management using Python.