
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from .predict import train_and_forecast, sample_forecasts
from .optimize import optimize_one_period

def run_end_to_end(data_path='data/sales_data.csv',n_mc=1000):
    pred=train_and_forecast(data_path)
    det=optimize_one_period(pred['forecast'])
    samples=sample_forecasts(pred,n_mc)
    objs=[]
    allocs=[]
    for s in samples:
        r=optimize_one_period(s)
        objs.append(r['objective'])
        allocs.append(r['allocations'])
    return {'predict':pred,'deterministic':det,
            'mc_objectives':np.array(objs),
            'mc_allocations':pd.DataFrame(allocs)}

def plot_forecast_with_interval(pred,out_path=None):
    fig,ax=plt.subplots(figsize=(7,4))
    ax.bar([0],[pred['forecast']])
    ax.errorbar([0],[pred['forecast']],yerr=[[pred['forecast']-pred['pi80_low']],[pred['pi80_high']-pred['forecast']]],fmt='o')
    ax.set_xticks([0]);ax.set_xticklabels(['Forecast'])
    fig.tight_layout()
    if out_path: fig.savefig(out_path)
    else: plt.show()

def plot_mc_objective_distribution(obj,out_path=None):
    fig,ax=plt.subplots(figsize=(7,4))
    sns.histplot(obj,kde=True,ax=ax)
    fig.tight_layout()
    if out_path: fig.savefig(out_path)
    else: plt.show()

def scenario_sensitivity(base_forecast,scales=[0.7,0.85,1.0,1.15,1.3]):
    rows=[]
    for s in scales:
        f=base_forecast*s
        r=optimize_one_period(f)
        rows.append({'scale':s,'forecast':f,'objective':r['objective']})
    return pd.DataFrame(rows)
