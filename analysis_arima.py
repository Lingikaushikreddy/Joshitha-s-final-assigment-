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
    try:
        arima_model.plot_diagnostics(figsize=(12, 8))
        plt.savefig('figures/arima_diagnostics.png')
        plt.close()
        print("ARIMA diagnostics plot saved to figures/arima_diagnostics.png")
    except Exception as e:
        print(f"Error saving ARIMA diagnostics plot: {e}")
        plt.close()
        raise
    
    return arima_model

if __name__ == "__main__":
    run_arima_analysis()
