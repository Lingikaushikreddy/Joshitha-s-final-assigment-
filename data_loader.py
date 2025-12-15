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
