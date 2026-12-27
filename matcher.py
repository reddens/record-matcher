import csv

def load_records(path):
    records = {}
    with open(path) as file:
        reader = csv.DictReader(file)
        for row in reader:
            records[row["ref"]] = row["amount"]
    return records

print(load_records("bank.csv"))
print(load_records("company.csv"))