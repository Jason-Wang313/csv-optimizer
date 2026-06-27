import csv
import tracemalloc
import time
import os

def analyze_csv_stream(filepath):
    """
    Analyzes a CSV file using a generator to minimize memory usage.
    Returns a dictionary of department averages.
    """
    print(f"--- Optimizing processing for: {filepath} ---")

    # 1. INSTRUMENTATION (Start the stopwatch)
    tracemalloc.start()
    start_time = time.time()

    # 2. STATE (Empty buckets)
    dept_totals = {}
    dept_counts = {}

    try:
        # 3. STREAM (Open the file safely)
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            # 4. LOOP (The Conveyor Belt)
            for row in reader:

                # 5. DEFENSE (Clean the data)
                if 'department' not in row or 'salary' not in row:
                    continue

                dept = row['department']
                try:
                    salary = int(row['salary'])
                except ValueError:
                    continue

                # 6. AGGREGATION (Fill the buckets)
                if dept not in dept_totals:
                    dept_totals[dept] = 0
                    dept_counts[dept] = 0

                dept_totals[dept] += salary
                dept_counts[dept] += 1

        # 7. RESULT (Calculate averages)
        results = {}
        print("\n--- Results ---")
        for dept in dept_totals:
            avg = dept_totals[dept] / dept_counts[dept]
            results[dept] = avg
            print(f"{dept}: ${avg:,.2f}")

        # 8. CLEANUP (Stop the stopwatch)
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        print(f"\nTime: {time.time() - start_time:.4f}s")
        print(f"Peak Memory: {peak / 10**6:.2f} MB")

        return results

    except FileNotFoundError:
        print(f"Error: File {filepath} not found.")
        return {}

# --- THE LAUNCH BUTTON ---
# This part actually runs the code when you press Play
if __name__ == "__main__":
    # We assume large_dataset.csv exists from your previous work
    target_file = 'large_dataset.csv'

    if os.path.exists(target_file):
        analyze_csv_stream(target_file)
    else:
        print("Please run generate_data.py first to create the CSV!")
