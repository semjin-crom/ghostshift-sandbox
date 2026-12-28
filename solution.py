import csv
from collections import defaultdict

def aggregate_sales(input_file):
    summary = defaultdict(float)
    with open(input_file, 'r', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            category = row['Category']
            amount = float(row['Amount'])
            summary[category] += amount
    return summary
