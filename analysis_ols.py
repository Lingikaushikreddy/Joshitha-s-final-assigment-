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
    try:
        with open('ols_summary.txt', 'w') as f:
            f.write(model.summary().as_text())
        print("OLS Summary saved to ols_summary.txt")
    except IOError as e:
        print(f"Error saving OLS summary: {e}")
        raise
    
    # --- Part 2: Multicollinearity (VIF) ---
    vif_data = pd.DataFrame()
    vif_data["feature"] = X.columns
    vif_data["VIF"] = [variance_inflation_factor(X.values, i) for i in range(len(X.columns))]
    try:
        vif_data.to_csv('vif_results.csv', index=False)
        print("VIF results saved to vif_results.csv")
    except IOError as e:
        print(f"Error saving VIF results: {e}")
        raise
    
    # --- Part 3: Residual Diagnostics ---
    residuals = model.resid
    
    # Create figures directory if it doesn't exist
    os.makedirs('figures', exist_ok=True)
    
    # 1. Normality
    # Histogram
    try:
        plt.figure(figsize=(10, 6))
        sns.histplot(residuals, kde=True)
        plt.title('Histogram of Residuals')
        plt.savefig('figures/residuals_histogram.png')
        plt.close()
        print("Residuals histogram saved to figures/residuals_histogram.png")
    except Exception as e:
        print(f"Error saving residuals histogram: {e}")
        plt.close()
        raise
    
    # Jarque-Bera
    jb_test = sms.jarque_bera(residuals)
    print(f"Jarque-Bera Test: Statistic={jb_test[0]:.4f}, p-value={jb_test[1]:.4f}")
    
    # 2. Serial Correlation
    # Durbin-Watson is in the summary, but let's print it explicitly or check ACF
    dw = sms.durbin_watson(residuals)
    print(f"Durbin-Watson Statistic: {dw:.4f}")
    
    # ACF Plot
    try:
        plt.figure(figsize=(10, 6))
        sm.graphics.tsa.plot_acf(residuals, lags=40)
        plt.savefig('figures/residuals_acf.png')
        plt.close()
        print("Residuals ACF plot saved to figures/residuals_acf.png")
    except Exception as e:
        print(f"Error saving residuals ACF plot: {e}")
        plt.close()
        raise
    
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
        try:
            with open('ols_robust_summary.txt', 'w') as f:
                f.write(robust_model.summary().as_text())
            print("Robust OLS Summary saved to ols_robust_summary.txt")
        except IOError as e:
            print(f"Error saving robust OLS summary: {e}")
            raise
    
    # --- Part 4: Time Instability (Rolling OLS) ---
    print("Running Rolling OLS...")
    # 6-month rolling window (approx 126 trading days)
    ROLLING_WINDOW_DAYS = 126  # Approx 6 months
    from statsmodels.regression.rolling import RollingOLS
    
    rolling = RollingOLS(Y, X, window=ROLLING_WINDOW_DAYS).fit()
    params = rolling.params
    
    # Plot Mkt_RF Beta over time
    try:
        plt.figure(figsize=(12, 6))
        params['Mkt_RF'].plot()
        plt.title('Rolling 6-Month Market Beta (Mkt-RF)')
        plt.ylabel('Beta Coefficient')
        plt.axhline(model.params['Mkt_RF'], color='r', linestyle='--', label='Static Beta')
        plt.legend()
        plt.savefig('figures/rolling_beta.png')
        plt.close()
        print("Rolling Beta plot saved to figures/rolling_beta.png")
    except Exception as e:
        print(f"Error saving rolling beta plot: {e}")
        plt.close()
        raise
    
    # --- Part 5: Summary Statistics ---
    summary_stats = data[['AAPL_Excess', 'Mkt_RF', 'SMB', 'HML']].describe()
    try:
        summary_stats.to_csv('summary_statistics.csv', index=True)
        print("Summary statistics saved to summary_statistics.csv")
    except IOError as e:
        print(f"Error saving summary statistics: {e}")
        raise
    
    return model

if __name__ == "__main__":
    run_ols_analysis()
