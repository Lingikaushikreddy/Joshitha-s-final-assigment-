# Individual Practical Assignment: Fama-French 3-Factor Analysis of Apple Inc. (AAPL)

**Student Name:** Joshitha
**Student ID:** [STUDENT_ID]
**Course:** FIN41660 – Individual Practical Assignment
**Date:** December 2025

---

## 1. Introduction

I have been a long-time user of Apple products, from my first iPod to my current MacBook. Watching the company's valuation soar past $3 trillion, I became curious about what fundamentally drives its stock price. Is it just general market enthusiasm, or are there specific risk factors at play?

The objective of this assignment is to analyze the determinants of Apple Inc. (AAPL) stock returns using the Fama-French 3-Factor Model. While the Capital Asset Pricing Model (CAPM) posits that market risk ($\beta$) is the sole driver of expected returns, empirical anomalies suggest otherwise. Fama and French (1993) introduced two additional factors—**Size (SMB)** and **Value (HML)**—to better explain the cross-section of stock returns.

This report replicates this methodology for AAPL over the period **January 2019 to January 2024**. This 5-year window is particularly interesting as it encompasses the pre-COVID stability, the 2020 market crash, the subsequent tech-led recovery, and the 2022 inflationary bear market. We aim to determine:
1.  How sensitive is AAPL to the broad market?
2.  Does AAPL behave like a "Small" or "Large" stock?
3.  Does AAPL behave like a "Value" or "Growth" stock?
4.  Are the model's assumptions valid, and how do we correct for violations?

---

## 2. Literature Review

### 2.1 The Capital Asset Pricing Model (CAPM)
Sharpe (1964) and Lintner (1965) developed the CAPM, which argues that investors are only compensated for systematic risk (market risk) that cannot be diversified away. The model is expressed as:
$$ E(R_i) - R_f = \beta_i (E(R_m) - R_f) $$
where $\beta_i$ measures the sensitivity of asset $i$ to market movements. A beta greater than 1 implies the asset is riskier than the market.

### 2.2 The Fama-French 3-Factor Model
Despite CAPM's theoretical elegance, empirical studies found that it failed to explain certain anomalies. Banz (1981) found the **"Size Effect"**, where small-cap stocks consistently outperformed large-cap stocks. Basu (1977) identified the **"Value Effect"**, where stocks with high Book-to-Market ratios (Value) outperformed those with low ratios (Growth).

Fama and French (1993) synthesized these findings into a 3-factor model:
$$ R_{i,t} - R_{f,t} = \alpha_i + \beta_{mkt} (R_{m,t} - R_{f,t}) + \beta_{smb} SMB_t + \beta_{hml} HML_t + \epsilon_t $$

*   **SMB (Small Minus Big):** The return spread between small and large companies. A positive coefficient implies the stock behaves like a small-cap; negative implies large-cap.
*   **HML (High Minus Low):** The return spread between high book-to-market (value) and low book-to-market (growth) companies. A positive coefficient implies value; negative implies growth.

For a company like Apple, one of the largest and most successful tech companies in the world, we hypothesize a **negative SMB coefficient** (Large Cap) and a **negative HML coefficient** (Growth). Modern research (e.g., Fama & French, 2015) has even extended this to 5 factors, adding Profitability and Investment, but the 3-factor model remains the industry standard for baseline analysis.

---

## 3. Data and Methodology

### 3.1 Data Description
We utilize daily data from **January 1, 2019, to January 1, 2024** (1,257 observations).
*   **Stock Data:** Adjusted closing prices for AAPL were sourced from Yahoo Finance. Daily returns were calculated as $R_t = \frac{P_t - P_{t-1}}{P_{t-1}}$.
*   **Factor Data:** The Market Excess Return ($Mkt-RF$), SMB, HML, and the Risk-Free Rate ($R_f$) were obtained from Kenneth French’s Data Library.

### 3.2 Summary Statistics
Table 1 presents the descriptive statistics for the variables.

| Variable | Mean | Std. Dev. | Min | Max |
|----------|------|-----------|-----|-----|
| **AAPL Excess** | 0.14% | 2.03% | -12.87% | 11.97% |
| **Mkt-RF** | 0.06% | 1.38% | -12.01% | 9.34% |
| **SMB** | -0.002% | 0.73% | -3.53% | 5.45% |
| **HML** | -0.004% | 1.13% | -5.03% | 6.73% |

*Table 1: Summary Statistics (Daily Returns)*

AAPL's average daily excess return (0.14%) was more than double the market's (0.06%), reflecting its strong performance during this period. However, it also exhibited higher volatility (Std Dev: 2.03% vs 1.38%).

---

## 4. Empirical Results (Pseudo Paper Replication)

### 4.1 OLS Regression Results
We estimated the Fama-French model using Ordinary Least Squares (OLS).

```
                            OLS Regression Results                            
==============================================================================
Dep. Variable:            AAPL_Excess   R-squared:                       0.700
Model:                            OLS   Adj. R-squared:                  0.699
Method:                 Least Squares   F-statistic:                     665.6
Date:                Tue, 02 Dec 2025   Prob (F-statistic):          1.08e-258
Time:                        03:13:46   Log-Likelihood:                 3871.1
No. Observations:                1257   AIC:                            -7734.
Df Residuals:                    1253   BIC:                            -7714.
Df Model:                           3                                         
Covariance Type:                  HC3                                         
==============================================================================
                 coef    std err          z      P>|z|      [0.025      0.975]
------------------------------------------------------------------------------
const          0.0007      0.000      2.194      0.028    7.37e-05       0.001
Mkt_RF         1.2088      0.029     41.400      0.000       1.152       1.266
SMB           -0.3678      0.054     -6.835      0.000      -0.473      -0.262
HML           -0.3738      0.028    -13.231      0.000      -0.429      -0.318
==============================================================================
Omnibus:                      217.433   Durbin-Watson:                   1.897
Prob(Omnibus):                  0.000   Jarque-Bera (JB):             2163.291
Skew:                           0.478   Prob(JB):                         0.00
Kurtosis:                       9.355   Cond. No.                         143.
==============================================================================
```

**Interpretation:**
1.  **Market Beta (1.21):** AAPL is a "high-beta" stock. For every 1% the market rises, AAPL tends to rise by 1.21%. This indicates it is more volatile than the broader market.
2.  **SMB (-0.37):** The coefficient is negative and statistically significant. This confirms that AAPL behaves as a **Large Cap** stock, which aligns with its status as the largest company by market capitalization.
3.  **HML (-0.37):** The coefficient is negative and significant. This indicates AAPL behaves as a **Growth Stock**. Investors price it based on future growth expectations rather than current book value.
4.  **Alpha (0.0007):** The constant is small but positive and significant (p=0.028). This suggests AAPL generated a small daily "abnormal return" that the 3 factors could not explain.

### 4.2 Multicollinearity Check
To ensure the independent variables are not highly correlated, we calculated the **Variance Inflation Factor (VIF)**.
*   Mkt-RF VIF: ~1.02
*   SMB VIF: ~1.05
*   HML VIF: ~1.04

All VIF values are well below the threshold of 5 (or 10), indicating that **multicollinearity is not a concern** in this model.

### 4.3 Time Instability (Rolling Beta)
The static OLS model assumes Beta is constant. However, the 2019-2024 period includes the COVID-19 crash. To test for instability, we ran a **6-month Rolling OLS**.

![Rolling Beta](figures/rolling_beta.png)
*Figure 1: Rolling 6-Month Market Beta*

**Analysis:** As seen in Figure 1, AAPL's beta was not constant. It spiked during the onset of COVID-19 (early 2020), reflecting increased sensitivity to systemic shocks. It later stabilized around 1.2. This suggests that while the static model is a good average, it misses dynamic risk shifts.

---

## 5. Residual Diagnostics & Solutions

We performed diagnostic tests on the OLS residuals to validate the Gauss-Markov assumptions.

### 5.1 Normality
*   **Test:** Jarque-Bera Test
*   **Result:** Statistic = 2163.29 (p < 0.001).
*   **Conclusion:** We **reject the null hypothesis of normality**. The histogram (Figure 2) shows "fat tails"—extreme positive and negative returns happen more often than a normal distribution predicts. This is a stylized fact of financial returns (Leptokurtosis).
*   **Implication:** While OLS estimators remain unbiased, standard t-tests might be misleading in small samples. In large samples (N=1257), the Central Limit Theorem mitigates this.

![Histogram of Residuals](figures/residuals_histogram.png)
*Figure 2: Histogram of Residuals*

### 5.2 Serial Correlation
*   **Test:** Durbin-Watson
*   **Result:** 1.897.
*   **Conclusion:** The value is close to 2, indicating **no severe first-order serial correlation**. The ACF plot (Figure 3) confirms that most autocorrelations are within the 95% confidence bounds.

![ACF Plot](figures/residuals_acf.png)
*Figure 3: Autocorrelation Function (ACF) of Residuals*

### 5.3 Heteroskedasticity
*   **Test:** White Test
*   **Result:** p-value = 0.0005.
*   **Conclusion:** We **reject the null hypothesis of homoskedasticity**. The variance of errors is not constant; periods of high volatility (like 2020) are followed by more high volatility.
*   **Correction:** We re-estimated the model using **HC3 Robust Standard Errors**. The coefficients in Table 2 are the same as the standard OLS, but the standard errors (and thus p-values) have been corrected to be robust to this heteroskedasticity.

---

## 6. Residual Analysis Using ARIMA

To capture any remaining structure in the residuals that the Fama-French factors missed, we fitted an **ARIMA (AutoRegressive Integrated Moving Average)** model.

**Model Selection:** `auto_arima` selected an **ARIMA(2,0,0)** model.
$$ \epsilon_t = 0.04 \epsilon_{t-1} - 0.06 \epsilon_{t-2} + \nu_t $$

**Interpretation:**
The residuals show a weak dependence on the past two days' errors.
*   **Why?** The Fama-French model accounts for fundamental risk factors. The remaining autocorrelation likely represents **market microstructure effects** (e.g., bid-ask bounce) or **short-term investor overreaction/underreaction** to news that isn't immediately priced in.
*   However, the coefficients are small (< 0.1), meaning the economic magnitude of this predictability is negligible. The Fama-French model has done a good job of "whitening" the residuals.

![ARIMA Diagnostics](figures/arima_diagnostics.png)
*Figure 4: ARIMA Diagnostics*

---

## 7. Challenges and Limitations

This project was not without challenges. 
1.  **Data Alignment:** Merging the Yahoo Finance stock data with the Fama-French factors required careful date alignment, as trading holidays sometimes differ or data is missing.
2.  **Heteroskedasticity:** The initial OLS regression showed significant heteroskedasticity. This was expected given the volatile nature of stock returns, especially during the pandemic, but it required me to research and implement Robust Standard Errors (HC3) to ensure my t-statistics were valid.
3.  **Model Limitations:** The Fama-French 3-factor model, while powerful, is a static model. As shown by the rolling beta analysis, risk parameters change over time. A more advanced approach might use a GARCH model to explicitly model the changing volatility.

---

## 8. Conclusion

This study analyzed Apple Inc.'s stock returns using the Fama-French 3-Factor Model. We found that AAPL is a **high-beta (1.21)**, **Large-Cap**, **Growth** stock. The model explains 70% of the variation in returns.

Diagnostic tests revealed that while the model suffers from non-normality and heteroskedasticity (common in finance), these were effectively addressed using robust standard errors. The rolling beta analysis highlighted the time-varying nature of risk, particularly during the COVID-19 pandemic. Finally, ARIMA analysis confirmed that the 3-factor model leaves very little structural information in the residuals, validating it as a robust tool for asset pricing.

---

## 9. References
1. Banz, R. W. (1981). The relationship between return and market value of common stocks. *Journal of Financial Economics*.
2. Basu, S. (1977). Investment performance of common stocks in relation to their price-earnings ratios: A test of the efficient market hypothesis. *The Journal of Finance*.
3. Fama, E. F., & French, K. R. (1993). Common risk factors in the returns on stocks and bonds. *Journal of Financial Economics*.
4. Fama, E. F., & French, K. R. (2015). A five-factor asset pricing model. *Journal of Financial Economics*.
5. Lintner, J. (1965). The valuation of risk assets and the selection of risky investments in stock portfolios and capital budgets. *The Review of Economics and Statistics*.
6. Sharpe, W. F. (1964). Capital asset prices: A theory of market equilibrium under conditions of risk. *The Journal of Finance*.

---

## Appendix A: Python Code

### A.1 Data Loader (`data_loader.py`)
```python
import pandas as pd
import yfinance as yf
import pandas_datareader.data as web
import os

def load_data(start_date='2019-01-01', end_date='2024-01-01'):
    """
    Downloads AAPL stock data and Fama-French 3 Factors.
    Merges them into a single DataFrame and calculates Excess Returns.
    """
    print("Downloading AAPL data...")
    aapl = yf.download('AAPL', start=start_date, end=end_date, progress=False)
    
    # Calculate daily returns
    # yfinance returns a MultiIndex columns if not flattened, but for single ticker it might be fine.
    # Let's ensure we handle it correctly.
    if isinstance(aapl.columns, pd.MultiIndex):
        aapl = aapl.xs('AAPL', axis=1, level=1)
    
    # Calculate simple returns
    # With auto_adjust=True (default), 'Close' is the adjusted close.
    price_col = 'Adj Close' if 'Adj Close' in aapl.columns else 'Close'
    aapl_returns = aapl[price_col].pct_change().dropna()
    aapl_returns.name = 'AAPL_Ret'
    
    print("Downloading Fama-French 3 Factors...")
    # Fama-French data from Kenneth French's library
    # 'F-F_Research_Data_Factors_daily' is the dataset name for daily factors
    try:
        ff_factors = web.DataReader('F-F_Research_Data_Factors_daily', 'famafrench', start=start_date, end=end_date)[0]
    except Exception as e:
        print(f"Error downloading Fama-French data: {e}")
        return None

    # Fama-French factors are in percentages (e.g., 0.5 means 0.5%), so divide by 100
    ff_factors = ff_factors / 100.0
    
    # Merge datasets
    print("Merging datasets...")
    data = pd.merge(aapl_returns, ff_factors, left_index=True, right_index=True, how='inner')
    
    # Calculate Excess Returns for AAPL
    data['AAPL_Excess'] = data['AAPL_Ret'] - data['RF']
    
    # Rename columns for clarity (Mkt-RF is often just Mkt-RF in the library, but let's be safe)
    data.rename(columns={'Mkt-RF': 'Mkt_RF'}, inplace=True)
    
    print(f"Data loaded successfully. Shape: {data.shape}")
    print(data.head())
    
    # Save to CSV
    os.makedirs('data', exist_ok=True)
    try:
        data.to_csv('data/processed_data.csv', index=True)
        print("Data saved to data/processed_data.csv")
    except IOError as e:
        print(f"Error saving processed data: {e}")
        raise
    return data

if __name__ == "__main__":
    load_data()
```

### A.2 OLS Analysis (`analysis_ols.py`)
```python
import pandas as pd
import statsmodels.api as sm
import statsmodels.stats.api as sms
from statsmodels.stats.outliers_influence import variance_inflation_factor
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_ols_analysis():
    # Load data
    data = pd.read_csv('data/processed_data.csv', index_col='Date', parse_dates=True)
    
    # Define variables
    Y = data['AAPL_Excess']
    X = data[['Mkt_RF', 'SMB', 'HML']]
    X = sm.add_constant(X)
    
    # Run OLS
    model = sm.OLS(Y, X).fit()
    
    # Save Summary
    with open('ols_summary.txt', 'w') as f:
        f.write(model.summary().as_text())
    print("OLS Summary saved to ols_summary.txt")
    
    # --- Part 2: Multicollinearity (VIF) ---
    vif_data = pd.DataFrame()
    vif_data["feature"] = X.columns
    vif_data["VIF"] = [variance_inflation_factor(X.values, i) for i in range(len(X.columns))]
    vif_data.to_csv('vif_results.csv', index=False)
    print("VIF results saved to vif_results.csv")
    
    # --- Part 3: Residual Diagnostics ---
    residuals = model.resid
    
    # Create figures directory if it doesn't exist
    os.makedirs('figures', exist_ok=True)
    
    # 1. Normality
    # Histogram
    plt.figure(figsize=(10, 6))
    sns.histplot(residuals, kde=True)
    plt.title('Histogram of Residuals')
    plt.savefig('figures/residuals_histogram.png')
    plt.close()
    
    # Jarque-Bera
    jb_test = sms.jarque_bera(residuals)
    print(f"Jarque-Bera Test: Statistic={jb_test[0]:.4f}, p-value={jb_test[1]:.4f}")
    
    # 2. Serial Correlation
    # Durbin-Watson is in the summary, but let's print it explicitly or check ACF
    dw = sms.durbin_watson(residuals)
    print(f"Durbin-Watson Statistic: {dw:.4f}")
    
    # ACF Plot
    plt.figure(figsize=(10, 6))
    sm.graphics.tsa.plot_acf(residuals, lags=40)
    plt.savefig('figures/residuals_acf.png')
    plt.close()
    
    # 3. Heteroskedasticity
    # Breusch-Pagan
    bp_test = sms.het_breuschpagan(residuals, model.model.exog)
    print(f"Breusch-Pagan Test: LM Stat={bp_test[0]:.4f}, p-value={bp_test[1]:.4f}")
    
    # White Test
    white_test = sms.het_white(residuals, model.model.exog)
    print(f"White Test: LM Stat={white_test[0]:.4f}, p-value={white_test[1]:.4f}")
    
    # Save diagnostic test results to file
    try:
        with open('diagnostic_tests.txt', 'w') as f:
            f.write("=== Residual Diagnostic Tests ===\n\n")
            f.write(f"Jarque-Bera Test:\n")
            f.write(f"  Statistic: {jb_test[0]:.4f}\n")
            f.write(f"  p-value: {jb_test[1]:.4f}\n\n")
            f.write(f"Durbin-Watson Statistic: {dw:.4f}\n\n")
            f.write(f"Breusch-Pagan Test:\n")
            f.write(f"  LM Statistic: {bp_test[0]:.4f}\n")
            f.write(f"  p-value: {bp_test[1]:.4f}\n\n")
            f.write(f"White Test:\n")
            f.write(f"  LM Statistic: {white_test[0]:.4f}\n")
            f.write(f"  p-value: {white_test[1]:.4f}\n")
        print("Diagnostic test results saved to diagnostic_tests.txt")
    except IOError as e:
        print(f"Error saving diagnostic tests: {e}")
        # Continue execution even if file write fails
    
    # --- Correction (if needed) ---
    # If Heteroskedasticity is present (p < 0.05), use Robust SE
    if bp_test[1] < 0.05 or white_test[1] < 0.05:
        print("Heteroskedasticity detected. Re-running with HC3 Robust Standard Errors.")
        robust_model = sm.OLS(Y, X).fit(cov_type='HC3')
        with open('ols_robust_summary.txt', 'w') as f:
            f.write(robust_model.summary().as_text())
        print("Robust OLS Summary saved to ols_robust_summary.txt")
    
    # --- Part 4: Time Instability (Rolling OLS) ---
    print("Running Rolling OLS...")
    # 6-month rolling window (approx 126 trading days)
    ROLLING_WINDOW_DAYS = 126  # Approx 6 months
    from statsmodels.regression.rolling import RollingOLS
    
    rolling = RollingOLS(Y, X, window=ROLLING_WINDOW_DAYS).fit()
    params = rolling.params
    
    # Plot Mkt_RF Beta over time
    plt.figure(figsize=(12, 6))
    params['Mkt_RF'].plot()
    plt.title('Rolling 6-Month Market Beta (Mkt-RF)')
    plt.ylabel('Beta Coefficient')
    plt.axhline(model.params['Mkt_RF'], color='r', linestyle='--', label='Static Beta')
    plt.legend()
    plt.savefig('figures/rolling_beta.png')
    plt.close()
    print("Rolling Beta plot saved to figures/rolling_beta.png")
    
    # --- Part 5: Summary Statistics ---
    summary_stats = data[['AAPL_Excess', 'Mkt_RF', 'SMB', 'HML']].describe()
    summary_stats.to_csv('summary_statistics.csv', index=True)
    print("Summary statistics saved to summary_statistics.csv")
    
    return model

if __name__ == "__main__":
    run_ols_analysis()
```

### A.3 ARIMA Analysis (`analysis_arima.py`)
```python
import pandas as pd
import statsmodels.api as sm
import pmdarima as pm
import matplotlib.pyplot as plt
import os

def run_arima_analysis():
    # Load data and re-run OLS to get residuals
    # (Alternatively, we could have saved residuals to a file, but re-running is fast)
    data = pd.read_csv('data/processed_data.csv', index_col='Date', parse_dates=True)
    Y = data['AAPL_Excess']
    X = data[['Mkt_RF', 'SMB', 'HML']]
    X = sm.add_constant(X)
    model = sm.OLS(Y, X).fit()
    residuals = model.resid
    
    print("Fitting ARIMA model to residuals...")
    
    # Auto-ARIMA to find best (p,d,q)
    # We expect (0,0,0) or small orders since we already removed systematic risk factors
    arima_model = pm.auto_arima(residuals, 
                                start_p=0, start_q=0,
                                max_p=5, max_q=5,
                                d=None,           # Let model determine 'd'
                                seasonal=False,   # No seasonality expected in daily residuals
                                stepwise=True,
                                trace=True,
                                error_action='ignore',  
                                suppress_warnings=True)
    
    print(f"Best ARIMA order: {arima_model.order}")
    
    # Save Summary
    try:
        with open('arima_summary.txt', 'w') as f:
            f.write(str(arima_model.summary()))
        print("ARIMA Summary saved to arima_summary.txt")
    except IOError as e:
        print(f"Error saving ARIMA summary: {e}")
        raise
    
    # Create figures directory if it doesn't exist
    os.makedirs('figures', exist_ok=True)
    
    # Diagnostics Plot
    arima_model.plot_diagnostics(figsize=(12, 8))
    plt.savefig('figures/arima_diagnostics.png')
    plt.close()
    
    return arima_model

if __name__ == "__main__":
    run_arima_analysis()
```
