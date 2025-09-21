import csv
import json

# Open and load CSV file
with open('orario.csv', 'r') as file:
    csv_reader = csv.reader(file)
    data = list(csv_reader)

HANDLE_UNPARSED_DATA = False

# Intervals
# monday: col 2-7
# tuesday: col 8-13
# wednesday: col 14-19
# thursday: col 20-25
# friday: col 26-33
teachers = {}

for row in range(2, len(data)):
    teacher_name = data[row][1]
    
    print(f"Teacher: {teacher_name}")

    teachers[teacher_name] = [
        ["", "", "", "", "", ""], # Monday
        ["", "", "", "", "", ""], # Tuesday
        ["", "", "", "", "", ""], # Wednesday
        ["", "", "", "", "", ""], # Thursday
        ["", "", "", "", "", "", "", ""], # Friday
    ]

    for i, col in enumerate(data[row]):
        if col == "":
            if not HANDLE_UNPARSED_DATA:
                continue

            # If data is not correctly parsed in the CSV, we might need to fix it
            # Unless this is first hour of the day, get the previous hour class and check if anywhere in this hour
            # they have another class. If not, set this hour to that class
            # also, it must not be the last two hours of friday
            if i not in [0, 1, 2, 8, 14, 20, 26, 32, 33]:
                if 2 <= i < 8:
                    previous_class = teachers[teacher_name][0][i-3]
                    # Check all cells in this column for that class
                    found = False
                    for r in range(2, len(data)):
                        cell_value = data[r][i]
                        if "," in cell_value:
                            cell_value = cell_value.split(",")[0].strip()
                        if cell_value == previous_class:
                            found = True
                            break
                    if not found:
                        response = input(f"Set {teacher_name} hour {i-1} on Monday to '{previous_class}'? (y/n): ")
                        if response.lower() == 'y':
                            teachers[teacher_name][0][i-2] = previous_class
                elif 8 <= i < 14:
                    previous_class = teachers[teacher_name][1][i-9]
                    found = False
                    for r in range(2, len(data)):
                        cell_value = data[r][i]
                        if "," in cell_value:
                            cell_value = cell_value.split(",")[0].strip()
                        if cell_value == previous_class:
                            found = True
                            break
                    if not found:
                        response = input(f"Set {teacher_name} hour {i-7} on Tuesday to '{previous_class}'? (y/n): ")
                        if response.lower() == 'y':
                            teachers[teacher_name][1][i-8] = previous_class
                elif 14 <= i < 20:
                    previous_class = teachers[teacher_name][2][i-15]
                    found = False
                    for r in range(2, len(data)):
                        cell_value = data[r][i]
                        if "," in cell_value:
                            cell_value = cell_value.split(",")[0].strip()
                        if cell_value == previous_class:
                            found = True
                            break
                    if not found:
                        response = input(f"Set {teacher_name} hour {i-13} on Wednesday to '{previous_class}'? (y/n): ")
                        if response.lower() == 'y':
                            teachers[teacher_name][2][i-14] = previous_class
                elif 20 <= i < 26:
                    previous_class = teachers[teacher_name][3][i-21]
                    found = False
                    for r in range(2, len(data)):
                        cell_value = data[r][i]
                        if "," in cell_value:
                            cell_value = cell_value.split(",")[0].strip()
                        if cell_value == previous_class:
                            found = True
                            break
                    if not found:
                        response = input(f"Set {teacher_name} hour {i-19} on Thursday to '{previous_class}'? (y/n): ")
                        if response.lower() == 'y':
                            teachers[teacher_name][3][i-20] = previous_class
                elif 26 <= i < 34:
                    previous_class = teachers[teacher_name][4][i-27]
                    found = False
                    for r in range(2, len(data)):
                        cell_value = data[r][i]
                        if "," in cell_value:
                            cell_value = cell_value.split(",")[0].strip()
                        if cell_value == previous_class:
                            found = True
                            break
                    if not found:
                        response = input(f"Set {teacher_name} hour {i-25} on Friday to '{previous_class}'? (y/n): ")
                        if response.lower() == 'y':
                            teachers[teacher_name][4][i-26] = previous_class
            pass

        else:
            # Classname processing
            if "," in col:
                col = col.split(",")[0].strip()

            # Actually populating
            if 2 <= i < 8: # Monday
                print(i, col)
                teachers[teacher_name][0][i-2] = col
            elif 8 <= i < 14: # Tuesday
                print(i, col)
                teachers[teacher_name][1][i-8] = col
            elif 14 <= i < 20: # Wednesday
                print(i, col)
                teachers[teacher_name][2][i-14] = col
            elif 20 <= i < 26: # Thursday
                print(i, col)
                teachers[teacher_name][3][i-20] = col
            elif 26 <= i < 34: # Friday
                print(i, col)
                teachers[teacher_name][4][i-26] = col

with open("orario.json", "w") as json_file:
    json.dump(teachers, json_file, indent=4)