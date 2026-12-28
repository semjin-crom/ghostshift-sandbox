import csv
import statistics

def aggregate_csv(filename):
    with open(filename, mode='r', newline='') as file:
        reader = csv.reader(file)
        headers = next(reader)
        data = [list(map(float, row)) for row in reader]

    sums = [sum(column) for column in zip(*data)]
    averages = [statistics.mean(column) for column in zip(*data)]
    return headers, sums, averages