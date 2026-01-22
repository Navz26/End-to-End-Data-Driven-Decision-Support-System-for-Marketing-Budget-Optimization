
# src/predict.py
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from scipy import stats

def train_and_forecast(data_path="data/sales_data.csv", target_col="sales", horizon=1, method="linear_trend"):
    df = pd.read_csv(data_path)
    y = df[target_col].astype(float).values
    if len(y) < 5:
        mean = float(np.mean(y))
        resid_std = float(np.std(y - mean)) if len(y) > 1 else max(1.0, 0.1 * abs(mean))
        z = stats.norm.ppf(0.9)
        return {"forecast": mean,"resid_std": resid_std,"pi80_low": mean - z*resid_std,"pi80_high": mean + z*resid_std,"method":"mean_fallback"}

    X = np.arange(len(y)).reshape(-1,1)
    model = LinearRegression().fit(X,y)
    forecast = float(model.predict(np.array([[len(y)+(horizon-1)]]))[0])
    resid = y - model.predict(X)
    resid_std = float(np.std(resid,ddof=1))
    z = stats.norm.ppf(0.9)
    return {"forecast": forecast,"resid_std": resid_std,"pi80_low": forecast - z*resid_std,"pi80_high": forecast + z*resid_std,"method":"linear_trend"}

def sample_forecasts(pred,n_samples=1000,random_state=42):
    np.random.seed(random_state)
    mu = pred["forecast"]
    sigma = max(1e-6, float(pred["resid_std"]))
    samples = np.random.normal(mu, sigma, n_samples)
    return np.clip(samples,0,None)
