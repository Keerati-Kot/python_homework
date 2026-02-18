import csv  
import os
import custom_module
from datetime import datetime

def read_employees():
    data_employees = {}
    rows = []
    try:
        with open("../csv/employees.csv", 'r') as file:
            reader = csv.reader(file)
            data_employees["fields"] = next(reader)
            for row in reader:
                rows.append(row)
            data_employees["rows"] = rows
    except Exception as e:
        print(f"An error occurred: {e}")
        
    return data_employees

employees = read_employees()

def column_index(column_name):
    return employees["fields"].index(column_name)
    
employee_id_column = column_index("employee_id")

def first_name(row_number):
    column = column_index("first_name")
    return employees["rows"][row_number][column]

def employee_find(employee_id):
        def employee_match(row):
            return int(row[employee_id_column]) == employee_id

        matches=list(filter(employee_match, employees["rows"]))
        return matches

def employee_find_2(employee_id):
   
   matches = list(filter(lambda row : int(row[employee_id_column]) == employee_id , employees["rows"]))
   return matches

def sort_by_last_name():
    last_name_column = column_index("last_name")
    sorted_employees = sorted(employees["rows"], key=lambda row: row[last_name_column])
    return sorted_employees

def employee_dict(row):
    emp_dict = {}


    for i in range(len(employees["fields"])):
        field = employees["fields"][i]
        value = row[i]
        

        if field == "employee_id":
            continue

        emp_dict[field] = value

    return emp_dict

def all_employees_dict():
    all_emp = {}

    for row in employees["rows"]:
        emp_id = row[employee_id_column]
        all_emp[emp_id] = employee_dict(row)

    return all_emp

def get_this_value():
    return os.getenv("THISVALUE")

def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)
    
def read_minuite():
    import csv

def read_minutes():
    minutes1 = {}
    minutes2 = {}

    rows1 = []
    rows2 = []

    
    with open("../csv/minutes1.csv", 'r') as file:
        reader = csv.reader(file)
        minutes1["fields"] = next(reader)

        for row in reader:
            rows1.append(tuple(row))

    minutes1["rows"] = rows1


    with open("../csv/minutes2.csv", 'r') as file:
        reader = csv.reader(file)
        minutes2["fields"] = next(reader)

        for row in reader:
            rows2.append(tuple(row))   

    minutes2["rows"] = rows2

    return minutes1, minutes2

minutes1, minutes2 = read_minutes()
print(minutes1)
print(minutes2)

def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    return set1.union(set2)

minutes_set = create_minutes_set()

def create_minutes_list():
    minutes_list = list(minutes_set)
    converted = map(lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")), minutes_list)
    return list(converted)
   
minutes_list = create_minutes_list()
print(minutes_list)