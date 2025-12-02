import csv
import time
import tracemalloc
import os
import sys

def process_with_list(filepath):
    print("\n--- Processing with LIST (The Bad Way) ---")
    tracemalloc.start()
    start_time = time.time()
    
    try:
        # THE KILLER LINE: Loading everything into a list
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            data = list(reader) 
    except FileNotFoundError:
        print(f"ERROR: Could not find file at {filepath}")
        return

    print(f"Loaded {len(data)} rows into RAM. Calculating...")

    dept_totals = {}
    dept_counts = {}

    for row in data:
        dept = row['department']
        salary = int(row['salary'])
        
        if dept not in dept_totals:
            dept_totals[dept] = 0
            dept_counts[dept] = 0
            
        dept_totals[dept] += salary
        dept_counts[dept] += 1
        
    for dept in dept_totals:
        avg = dept_totals[dept] / dept_counts[dept]
        print(f"{dept}: ${avg:,.2f}")
    
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"Time: {time.time() - start_time:.4f} seconds")
    print(f"Peak Memory: {peak / 10**6:.2f} MB")


def process_with_generator(filepath):
    print("\n--- Processing with GENERATOR (The Good Way) ---")
    tracemalloc.start()
    start_time = time.time()
    
    dept_totals = {}
    dept_counts = {}

    try:
        # THE FIX: We open the file and yield one row at a time
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # We iterate directly over the reader (which is a generator)
            # We NEVER create a list named 'data'
            for row in reader:
                dept = row['department']
                salary = int(row['salary'])
                
                if dept not in dept_totals:
                    dept_totals[dept] = 0
                    dept_counts[dept] = 0
                    
                dept_totals[dept] += salary
                dept_counts[dept] += 1
                
        for dept in dept_totals:
            avg = dept_totals[dept] / dept_counts[dept]
            print(f"{dept}: ${avg:,.2f}")

    except FileNotFoundError:
        print(f"ERROR: Could not find file at {filepath}")
        return

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"Time: {time.time() - start_time:.4f} seconds")
    print(f"Peak Memory: {peak / 10**6:.2f} MB")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, 'large_dataset.csv')

    if not os.path.exists(file_path):
        print(f"❌ Data not found at: {file_path}")
    else:
        # Run both to compare
        process_with_list(file_path)
        process_with_generator(file_path)