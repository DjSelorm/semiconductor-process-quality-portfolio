# this is a simple script to generate synthetic data for semiconductor wafers
#this is the data-generation stage of a semiconductor manufacturing analytics project


import numpy as np  # pyright: ignore[reportMissingImports, reportMissingModuleSource] # Library for numerical calculations
import pandas as pd  # pyright: ignore[reportMissingImports, reportMissingModuleSource] # Library for creating and analysing tables

def generate(n=1000, seed=42):      # Function to generate 1,000 wafers by default
    rng = np.random.default_rng(seed)  # Initialise random number generator

    steps = ["Oxidation", "Lithography", "Etching", "Deposition", "CMP"]  # Manufacturing processes

    df = pd.DataFrame({             # Create a dataset (DataFrame)
        "wafer_id": np.arange(1, n + 1),              # Assign unique IDs to wafers
        "temperature_c": rng.normal(400, 25, n),      # Generate temperatures (mean=400, SD=25)
        "pressure_torr": rng.normal(2.0, 0.3, n),     # Generate pressures (mean=2.0, SD=0.3)
        "gas_flow_sccm": rng.normal(150, 15, n),      # Generate gas flow measurements
        "etch_rate_nm_min": rng.normal(80, 10, n),    # Generate etch rates
        "voltage_v": rng.normal(220, 8, n),           # Generate voltage measurements
        "current_ma": rng.normal(500, 40, n),         # Generate current measurements
        "process_step": rng.choice(steps, n),         # Randomly assign a manufacturing process
    })

    # Defect risk increases with higher temperature and lower pressure
    z = 0.03 * (df.temperature_c - 400) - 1.5 * (df.pressure_torr - 2) - 2.2

    p = 1 / (1 + np.exp(-z))        # Convert risk scores into probabilities (sigmoid function)

    df["defect_label"] = (rng.random(n) < p).astype(int)  # Assign 1=defective, 0=non-defective

    return df                       # Return the completed dataset

if __name__ == "__main__":          # Execute only when this file is run directly
    generate().to_csv("data/wafers.csv", index=False)  # Generate and save dataset as CSV
    print("Saved data/wafers.csv")  # Display confirmation message
