import csv

def load_records(path):
    records = {}
    with open(path) as file:
        reader = csv.DictReader(file)
        for row in reader:
            records[row["ref"]] = row["amount"]
    return records

def compare(bank, company):
    for ref in sorted(set(bank) | set(company)):
        if ref not in bank:
            print(f"MISSING FROM BANK {ref}")
        elif ref not in company:
            print(f"MISSING FROM COMPANY {ref}")
        elif bank[ref] == company[ref]:
            print(f"MATCHED {ref}")
        else:
            print(f"AMOUNT DIFFERS {ref} bank {bank[ref]}, company {company[ref]}")


bank = load_records("bank.csv")
company = load_records("company.csv")

compare(bank, company)