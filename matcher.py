import csv
with open("bank.csv") as bankFile:
    reader = csv.DictReader(bankFile)
    for row in reader:
        print(row)