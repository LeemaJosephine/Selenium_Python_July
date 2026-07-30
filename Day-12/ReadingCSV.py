import csv

with open("employees.csv", "r") as csvfile:
    # reader = csv.reader(csvfile)
    #
    # for row in reader:
    #     print(row)

    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row["ID"], row["Name"], row["Department"])