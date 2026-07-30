import csv

employees = [{
    "ID" : 101,
    "Name" : "Leema",
    "Department" : "Computer Science"
},
{
    "ID" : 102,
    "Name" : "Leema",
    "Department" : "Computer Science"
},
{
    "ID" : 103,
    "Name" : "Leema",
    "Department" : "Computer Science"
}
]


with open("employees.csv", "w") as csvfile:

    # writer = csv.writer(csvfile)
    # writer.writerow(["Name", "Age"])
    # writer.writerow(["John", "18"])
    # writer.writerow(["Test", "19"])
    # writer.writerow(["User", "19"])

    writer = csv.DictWriter(csvfile, fieldnames=employees[0].keys())
    writer.writeheader()
    writer.writerows(employees)
