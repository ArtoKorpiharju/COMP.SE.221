import requests
from datetime import datetime
from collections import defaultdict
import matplotlib.pyplot as plt

# Minimum date due to API limitations
MIN_DATE = datetime(2014, 1, 1)

# AI generated function for getting the dates from user
# Dates must be after MIN_DATE, end date must be after start date and difference must be under 2 years
def ask_dates():
    while True:
        start_str = input("Enter start date (YYYY-MM-DD): ")
        end_str = input("Enter end date (YYYY-MM-DD): ")

        try:
            start = datetime.strptime(start_str, "%Y-%m-%d")
            end = datetime.strptime(end_str, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.\n")
            continue

        # 1) Both dates must be on/after 2014-01-01
        if start < MIN_DATE or end < MIN_DATE:
            print("Both dates must be on or after 2014-01-01.\n")
            continue

        # 2) End date must be after start date
        if end <= start:
            print("End date must be after start date.\n")
            continue

        # 3) Difference must be 2 years or less
        # Here we approximate 2 years as 730 days; adjust if needed.
        diff_days = (end - start).days
        if diff_days > 730:
            print("The difference between dates must be 2 years or less.\n")
            continue

        # All checks passed: return ISO 8601 strings
        start_iso = start.strftime("%Y-%m-%dT00:00:00Z")
        end_iso = end.strftime("%Y-%m-%dT00:00:00Z")
        return start_iso, end_iso


# AI function for creating a matplotlib chart for the data
# if there is under week of hourly data uses displays hourly data if over displays daily
def plot_api_data(response_json):
    # Extract data from the nested structure
    data = response_json['data']
    
    # Convert to Python datetime objects and sort by startTime (newest first -> oldest)
    for d in data:
        d["startTime"] = datetime.fromisoformat(d["startTime"].replace("Z", "+00:00"))
    data.sort(key=lambda x: x["startTime"])  # Keep chronological order

    # Decide aggregation based on data size
    n = len(data)
    # if over a week of data use daily
    if n > 168:
        # Aggregate to daily sums
        daily_sums = defaultdict(float)
        for d in data:
            day = d["startTime"].date()
            daily_sums[day] += d["value"]
        
        # Prepare data (oldest first for proper timeline)
        dates = sorted(daily_sums.keys())
        y = [daily_sums[date] for date in dates]
        x_labels = [date.strftime("%Y-%m-%d") for date in dates]
        xlabel = "Date (daily)"
    else:
        # Use hourly data directly
        y = [d["value"] for d in data]
        x_labels = [d["startTime"].strftime("%m-%d\n%H:00") for d in data]
        xlabel = "Time (hourly)"

    # Colors: green for positive, red for negative
    colors = ['green' if val >= 0 else 'red' for val in y]

    # Create the plot
    fig, ax = plt.subplots(figsize=(max(12, len(y)*0.4), 6))
    bars = ax.bar(range(len(y)), y, color=colors, alpha=0.7)
    
    # Customize x-axis
    ax.set_xticks(range(len(x_labels)))
    ax.set_xticklabels(x_labels, rotation=45, ha='right')
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Value (MWh/h)")
    ax.set_title(f"Imbalance power between Finland and Sweden - {'Daily' if n > 168 else 'Hourly'} Data")
    
    # Add value labels on bars
    for bar, value in zip(bars, y):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + (0.01 * max(y) if height >= 0 else -0.01 * abs(min(y))),
                f'{value:.1f}', ha='center', va='bottom' if height >= 0 else 'top', fontsize=8)

    plt.tight_layout()
    plt.show()

def main():
    # Define the URL
    url = "https://data.fingrid.fi/api/datasets/176/data/?pageSize=20000&sortOrder=asc" #&startTime=2026-02-09T00:00:00Z&endTime=2026-02-13T04:00:00Z

    # Define the headers with the API key
    api_key = input("Enter your Fingrad x-api-key: ").strip()
    headers = {
        "x-api-key": api_key
    }

    # Get iso formatted dates from user and add them to url of the request
    start_iso, end_iso = ask_dates()
    url += "&startTime=" + start_iso + "&endTime=" + end_iso

    # Make the GET request
    response = requests.get(url, headers=headers)

    # Check the result
    if response.status_code == 200:
        print("Success!")
        plot_api_data(response.json())
        
    else:
        print(f"Error: {response.status_code}")
        print(response.json()['message'])

if __name__ == "__main__":
    main()