import pandas as pd
import matplotlib.pyplot as plt
import os

# ================= CONFIG =================
CSV_PATH = "metrics/run_metrics.csv"
OUTPUT_DIR = "metrics/plots"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============== LOAD DATA =================
df = pd.read_csv(CSV_PATH)

models = df["Model"]

# ============== PLOTTING FUNCTION =================
def bar_plot(metric, ylabel, title, filename):
    plt.figure()
    plt.bar(models, df[metric])
    plt.ylabel(ylabel)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, filename))
    plt.close()

# ============== GENERATE PLOTS =================

bar_plot(
    metric="Steps",
    ylabel="Number of Steps",
    title="Steps-to-Goal Comparison",
    filename="steps_to_goal.png"
)

bar_plot(
    metric="Control_Effort",
    ylabel="Left + Right Actions",
    title="Control Effort Comparison",
    filename="control_effort.png"
)

bar_plot(
    metric="Avg_Lane_Error",
    ylabel="Average Lane Error",
    title="Lane Tracking Error Comparison",
    filename="lane_error.png"
)

bar_plot(
    metric="Oscillations",
    ylabel="Oscillation Count",
    title="Stability (Oscillations)",
    filename="oscillations.png"
)

bar_plot(
    metric="Time",
    ylabel="Time (seconds)",
    title="Task Completion Time",
    filename="time_taken.png"
)

print("✅ All plots generated successfully in metrics/plots/")
