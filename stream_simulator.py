import pandas as pd
import time
import random

# Load the full dataset
try:
    full_df = pd.read_csv('DevOps Engineering/Kaggle/Projects/E-Commerce Fraud Detection/dataset/transactions.csv')
except FileNotFoundError:
    print("Error: transactions.csv not found. Make sure the path is correct.")
    exit()

# --- Simulation ---
# This loop will run indefinitely to simulate a real-time stream of data.
# In each iteration, it takes a random sample of transactions and writes them
# to 'realtime_transactions.csv', overwriting the file each time.
# Power BI will be connected to this file.

output_path = 'DevOps Engineering/Kaggle/Projects/E-Commerce Fraud Detection/realtime_transactions.csv'
print(f"Starting data stream simulation. Outputting to {output_path}")

while True:
    try:
        # Get a random sample of transactions (between 10 and 50)
        sample_size = random.randint(10, 50)
        sample_df = full_df.sample(n=sample_size)

        # Write the sample to the output file
        sample_df.to_csv(output_path, index=False)

        print(f"Generated a new batch of {sample_size} transactions.")

        # Wait for 5 seconds before generating the next batch
        time.sleep(5)

    except KeyboardInterrupt:
        print("\nSimulation stopped.")
        break
    except Exception as e:
        print(f"An error occurred: {e}")
        break