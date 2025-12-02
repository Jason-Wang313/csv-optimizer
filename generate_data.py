import csv
import random
import time

def generate_large_csv(filename='large_dataset.csv', rows=1_000_000):
    print(f"Generating {rows} rows into {filename}...")
    start_time = time.time()
    
    headers = ['id', 'name', 'age', 'city', 'salary', 'department']
    cities = ['New York', 'London', 'Tokyo', 'Paris', 'Berlin', 'Mumbai', 'Singapore']
    departments = ['Engineering', 'Sales', 'HR', 'Marketing', 'Legal']
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        
        # Batch write for speed, but keep logic simple
        for i in range(rows):
            writer.writerow([
                i,
                f"Employee_{i}",
                random.randint(22, 65),
                random.choice(cities),
                random.randint(40000, 150000),
                random.choice(departments)
            ])
            
            if i % 100000 == 0:
                print(f"Created {i} rows...")

    end_time = time.time()
    print(f"Done! File size: approx {rows*45/1024/1024:.2f} MB")
    print(f"Time taken: {end_time - start_time:.2f} seconds")

if __name__ == '__main__':
    generate_large_csv()