from decimal import Decimal
import csv
import sys

def load_records(path):
    records = {}
    with open(path) as file:
        reader = csv.DictReader(file)
        for row in reader:
            records[row["ref"]] = row["amount"]
    return records

def to_number(text):
    return Decimal(text.replace(",", ""))

def compare(bank, company):
    for ref in sorted(set(bank) | set(company)):
        if ref not in bank:
            print(f"MISSING FROM BANK {ref}")
        elif ref not in company:
            print(f"MISSING FROM COMPANY {ref}")
        elif to_number(bank[ref]) == to_number(company[ref]):
            print(f"MATCHED {ref}")
        else:
            print(f"AMOUNT DIFFERS {ref} bank {bank[ref]}, company {company[ref]}")

if len(sys.argv) != 3:
    print("Usage: python matcher.py bank.csv company.csv")
    sys.exit(1)
bank = load_records(sys.argv[1])
company = load_records(sys.argv[2])

compare(bank, company)