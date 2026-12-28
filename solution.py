import csv
from collections import defaultdict

def aggregate_sales(input_file):
    summary = defaultdict(float)
    with open(input_file, mode='r') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            product = row['Product']
            sales = float(row['Sales'])
            summary[product] += sales
    return summary

if __name__ == '__main__':
    print(aggregate_sales('sales.csv'))