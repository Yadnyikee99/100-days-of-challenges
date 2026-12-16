production_data = [
    {"line": "Line A", "produced": 1000, "defects": 25},
    {"line": "Line B", "produced": 850, "defects": 40},
    {"line": "Line C", "produced": 1200, "defects": 18},
    {"line": "Line A", "produced": 950, "defects": 30},
    {"line": "Line B", "produced": 900, "defects": 20}
]

# 1. Calculate total units produced
total = 0

for data in production_data:
    total += data["produced"]

print(total)

# 2. Calculate total defective units.
defective_units = 0

for data in production_data:
    defective_units += data["defects"]

print(defective_units)

# 3. Calculate overall defect percentage
Overall_defect_percentage = (defective_units/total) * 100
print(Overall_defect_percentage)

# 4. Calculate production total for each line
production_by_line = {}

for data in production_data:

    line = data["line"]
    produced = data["produced"]

    if line in production_by_line:
        production_by_line[line] += produced
    else:
        production_by_line[line] = produced

print(production_by_line)


# 5. Find the manufacturing line with the highest defects
highest_defects = 0
highest_defects_line = None
for data in production_data:
    
    if data["defects"] > highest_defects:
        highest_defects = data["defects"]
        highest_defects_line = data["line"]

print(highest_defects)
print(highest_defects_line)

# 6. Calculate defect percentage for each line
highest_defect_percentage = 0
highest_defect_percentage_line = None
for data in production_data:
    data["defect_percentage"] = (data["defects"]/ data["produced"])*100
    if data["defect_percentage"] > highest_defect_percentage:
        highest_defect_percentage = data["defect_percentage"]
        highest_defect_percentage_line = data["line"]

print(highest_defect_percentage)
print(highest_defect_percentage_line)

for data in production_data:
    print(data["defect_percentage"])

# 7. Rank production line by defect percentage


line_summary = {}
for data in production_data:
    line = data["line"]
    produced = data["produced"]
    defects = data["defects"]

    if line in line_summary:
        line_summary[line]["produced"] += produced
        line_summary[line]["defects"] += defects
    else:
        line_summary[line] = {
            "produced": produced,
            "defects": defects
        }

for line, values in line_summary.items():
    defect_percentage = (values["defects"]/ values["produced"]) * 100
    values["defect_percentage"] = defect_percentage

    print(line, defect_percentage)


ranked_lines = sorted(
    line_summary.items(),
    key=lambda item: item[1]["defect_percentage"],
    reverse= False
)

for rank, (line,values) in enumerate(ranked_lines, start=1):
    print(f"Rank {rank}: {line} - {values['defect_percentage']:.2f}%")