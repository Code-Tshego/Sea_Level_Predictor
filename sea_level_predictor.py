import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
        # Import data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Line of best fit using all data (extend to 2050)
    res_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x_all = pd.Series(range(1880, 2051))
    y_all = res_all.slope * x_all + res_all.intercept
    ax.plot(x_all, y_all, label="Best fit (1880–2050)")

    # Line of best fit using data from year 2000 to the most recent (extend to 2050)
    recent = df[df["Year"] >= 2000]
    res_recent = linregress(recent["Year"], recent["CSIRO Adjusted Sea Level"])
    x_recent = pd.Series(range(2000, 2051))
    y_recent = res_recent.slope * x_recent + res_recent.intercept
    ax.plot(x_recent, y_recent, label="Best fit (2000–2050)")

    # Labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")
    ax.legend()

    # Save and return
    plt.savefig('sea_level_plot.png')
    return plt.gca()