import pandas as pd
from analysis import analyze_data
from visualization import plot_average

# Load data
data = pd.read_csv("data/students.csv")

# Analyze data
data = analyze_data(data)

# Print results
print("\nFinal Data:\n")
print(data)

# Visualize
plot_average(data)
