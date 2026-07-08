from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


CSV_FILE = Path("sample_temp.csv")
OUTPUT_FILE = Path("temperature_plot.png")
RESULTS_FILE = Path("results_summary.txt")
REQUIRED_COLUMNS = ["time_ms", "temperature_c"]


def classify_temperature(temp_c):
    if temp_c >= 50:
        return "FAIL"
    elif temp_c >= 40:
        return "WARN"
    else:
        return "NORMAL"


def main():
    if not CSV_FILE.exists():
        print(f"ERROR: CSV file not found: {CSV_FILE}")
        return

    try:
        df = pd.read_csv(CSV_FILE)
    except Exception as e:
        print(f"ERROR: Could not read CSV file: {e}")
        return

    if df.empty:
        print("ERROR: CSV file is empty.")
        return

    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing_columns:
        print(f"ERROR: Missing required columns: {missing_columns}")
        print(f"Available columns: {list(df.columns)}")
        return

    df["status"] = df["temperature_c"].apply(classify_temperature)

    min_temp = df["temperature_c"].min()
    max_temp = df["temperature_c"].max()
    avg_temp = df["temperature_c"].mean()

    if "FAIL" in df["status"].values:
        overall_result = "FAIL"
    elif "WARN" in df["status"].values:
        overall_result = "WARN"
    else:
        overall_result = "NORMAL"

    status_counts = df["status"].value_counts()

    summary_text = f"""Temperature Summary
-------------------
Minimum temperature: {min_temp:.2f} °C
Maximum temperature: {max_temp:.2f} °C
Average temperature: {avg_temp:.2f} °C
Overall result: {overall_result}

Status Counts
NORMAL: {status_counts.get("NORMAL", 0)}
WARN: {status_counts.get("WARN", 0)}
FAIL: {status_counts.get("FAIL", 0)}
"""

    print(summary_text)
    RESULTS_FILE.write_text(summary_text, encoding="utf-8")

    plt.figure(figsize=(10, 6))
    plt.plot(df["time_ms"], df["temperature_c"], marker="o", linestyle="-")
    plt.axhline(y=40, linestyle="--", label="WARN threshold: 40°C")
    plt.axhline(y=50, linestyle="--", label="FAIL threshold: 50°C")
    plt.title(f"Temperature vs. Time - Overall Result: {overall_result}")
    plt.xlabel("Time (ms)")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)

    print(f"\nPlot saved as {OUTPUT_FILE}")


if __name__ == "__main__":
    main()