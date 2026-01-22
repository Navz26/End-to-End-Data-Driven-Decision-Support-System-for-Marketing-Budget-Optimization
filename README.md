Marketing Decision Support System (DSS)
End-to-End Data-Driven Decision Support System for Marketing Budget Optimization

1) Overview
This project implements a Marketing Decision Support System (DSS) that helps organizations allocate marketing budgets across multiple channels using data-driven insights. The system integrates forecasting, uncertainty quantification, scenario analysis, and optimization to support informed managerial decision-making under uncertainty.
The DSS processes historical marketing data, simulates future outcomes, and recommends optimal budget allocations while accounting for risk and variability.


2) Key Objectives
Support semi-structured marketing decisions
Quantify uncertainty using Monte Carlo simulation
Provide actionable insights through optimization and visualization
Demonstrate applied skills in data analytics, modeling, and decision systems


3) Core Features
📂 CSV-based data ingestion for marketing channels
📈 Predictive modeling with confidence / prediction intervals
🎲 Monte Carlo simulations for uncertainty analysis
🔍 Scenario & sensitivity analysis (best, worst, and expected cases)
⚙️ Budget optimization using mathematical programming
📊 Automated visualization of forecasts, distributions, and allocations
💾 Export of all results as .csv and .png files


4) Technologies & Tools
Programming: Python 3.13
Data Analysis: pandas, numpy
Modeling & Simulation: scikit-learn, scipy
Optimization: PuLP (Linear Programming)
Visualization: matplotlib, seaborn


5) Project Structure
FinalProject/
│
├── data/                     # Input datasets (CSV files)
├── docs/                     # Documentation
│   ├── reflection.md         # Project reflection & learning outcomes
│   └── uncertainty_analysis.md
│
├── outputs/                  # Generated results
│   ├── *.png                 # Charts & visualizations
│   └── *.csv                 # Analytical outputs
│
├── src/                      # Source code
│   ├── analysis.py           # Scenario & sensitivity analysis
│   ├── predict.py            # Forecasting & prediction intervals
│   ├── optimize.py           # Budget optimization logic
│
├── run_final_project.py      # Main execution script
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
Installation & Setup

# Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate     # macOS / Linux
# venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt
Running the System
python run_final_project.py


6) Generated Outputs
All outputs are saved automatically in the outputs/ folder:
forecast_interval.png — Forecast with prediction intervals
mc_objective_dist.png — Monte Carlo objective distribution
scenario_sensitivity.csv — Scenario comparison results
mc_alloc_mean.csv — Mean optimized budget allocation
mc_alloc_std.csv — Allocation risk (standard deviation)


7) Use Case
This system is suitable for:
Marketing analytics teams
Business analysts
Decision-makers allocating limited budgets under uncertainty
Academic and applied DSS demonstrations


Note: This DSS supports decision-making but does not replace human judgment.


Author
Navpreet Kaur Badhwal
Bachelor of Computer Information Systems (CIS)
Student ID: 300212193