import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("C:\Projects_data_sc\Free_code_proj\epa-sea-level.csv")
    print(df.head())
    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))

# Scatter plot
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    slope, intercept, r, p, std_er = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])

    x_fit = list(range(df["Year"].min(), 2051))

    # Compute predicted y values
    y_fit = [slope * x + intercept for x in x_fit]

    # Plot line
    ax.plot(x_fit, y_fit, color="red", linewidth=2)
    

    # Create second line of best fit
    df_2000=df[df["Year"]>=2000]
    slope, intercept, r, p, std_er = linregress(df_2000["Year"], df_2000["CSIRO Adjusted Sea Level"])

    x_fit_2 = list(range(df_2000["Year"].min(), 2051))

    # Compute predicted y values
    y_fit_2 = [slope * x + intercept for x in x_fit_2]

    # Plot line
    ax.plot(x_fit_2, y_fit_2, color="green", linewidth=2)

    # Add labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()

draw_plot()