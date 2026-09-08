import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_fred_data.csv", index_col="date", parse_dates=True)
lag_results = pd.read_csv("outputs/lag_correlation_results.csv")

# --- Chart 1: Freight vs Industrial Production over time (dual axis) ---
fig, ax1 = plt.subplots(figsize=(12, 5))

color1 = "steelblue"
ax1.set_xlabel("Date")
ax1.set_ylabel("Cass Freight Index", color=color1)
ax1.plot(df.index, df["freight_shipments"], color=color1, linewidth=1.5, label="Freight Shipments")
ax1.tick_params(axis="y", labelcolor=color1)

ax2 = ax1.twinx()
color2 = "darkorange"
ax2.set_ylabel("Industrial Production Index", color=color2)
ax2.plot(df.index, df["industrial_production"], color=color2, linewidth=1.5, label="Industrial Production")
ax2.tick_params(axis="y", labelcolor=color2)

# Shade the recession period
in_recession = df["recession"] == 1
ax1.fill_between(df.index, ax1.get_ylim()[0], ax1.get_ylim()[1],
                  where=in_recession, color="gray", alpha=0.3)

plt.title("Freight Shipments vs. Industrial Production (2016-2026)")
fig.tight_layout()
plt.savefig("outputs/freight_vs_ip_chart.png", dpi=150)
print("Saved outputs/freight_vs_ip_chart.png")
plt.close()

# --- Chart 2: Correlation by lag ---
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(lag_results["lag_months"], lag_results["correlation"], marker="o", color="darkred")
ax.axvline(0, color="black", linewidth=0.8, linestyle="--")
ax.set_title("Freight-Industrial Production Correlation by Lag")
ax.set_xlabel("Lag (months, positive = freight leads)")
ax.set_ylabel("Correlation")
plt.tight_layout()
plt.savefig("outputs/correlation_by_lag_chart.png", dpi=150)
print("Saved outputs/correlation_by_lag_chart.png")
plt.close()