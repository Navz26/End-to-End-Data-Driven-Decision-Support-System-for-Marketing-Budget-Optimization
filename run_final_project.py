from src.analysis import run_end_to_end, plot_forecast_with_interval, plot_mc_objective_distribution, scenario_sensitivity
import pandas as pd
import os
import matplotlib.pyplot as plt  # import for showing plots

# Create outputs folder if it doesn't exist
os.makedirs('outputs', exist_ok=True)
print("Created 'outputs' folder (if it didn't exist)")

try:
    print("Running end-to-end analysis...")
    res = run_end_to_end()
    print("End-to-end analysis complete")

    pred = res['predict']
    det = res['deterministic']
    mc = res['mc_objectives']
    alloc = res['mc_allocations']

    # Plot forecast with interval
    forecast_file = 'outputs/forecast_interval.png'
    plot_forecast_with_interval(pred, forecast_file)
    print(f"Forecast interval plot saved to {forecast_file}")
    plt.show()  # Display the forecast plot

    # Plot Monte Carlo objective distribution
    mc_dist_file = 'outputs/mc_objective_dist.png'
    plot_mc_objective_distribution(mc, mc_dist_file)
    print(f"Monte Carlo objective distribution plot saved to {mc_dist_file}")
    plt.show()  # Display the MC objective plot

    # Scenario sensitivity
    sc = scenario_sensitivity(pred['forecast'])
    sc_file = 'outputs/scenario_sensitivity.csv'
    sc.to_csv(sc_file, index=False)
    print(f"Scenario sensitivity saved to {sc_file}")

    # Monte Carlo allocations: mean and std
    alloc_mean_file = 'outputs/mc_alloc_mean.csv'
    alloc_std_file = 'outputs/mc_alloc_std.csv'
    alloc.mean().to_csv(alloc_mean_file)
    alloc.std().to_csv(alloc_std_file)
    print(f"MC allocation mean saved to {alloc_mean_file}")
    print(f"MC allocation std saved to {alloc_std_file}")

    print("All outputs saved successfully!")

except Exception as e:
    print("An error occurred during execution:")
    print(e)
