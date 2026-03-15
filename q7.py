# EC2 size hierarchy
sizes = [
    "nano", "micro", "small", "medium", "large",
    "xlarge", "2xlarge", "4xlarge", "8xlarge",
    "16xlarge", "32xlarge"
]


# Function to recommend instance
def recommend_instance(instance, cpu):

    instance_type, size = instance.split(".")
    index = sizes.index(size)

    status = ""
    recommended_size = size

    if cpu < 20:
        status = "Underutilized"

        if index > 0:
            recommended_size = sizes[index - 1]

    elif cpu > 80:
        status = "Overutilized"

        if index < len(sizes) - 1:
            recommended_size = sizes[index + 1]

    else:
        status = "Optimized"

    return status, instance_type + "." + recommended_size


# Function to print table border
def print_border(widths):
    border = "+"
    for w in widths:
        border += "-" * (w + 2) + "+"
    print(border)


# Function to print row
def print_row(row, widths):
    line = "|"
    for i in range(len(row)):
        line += " " + str(row[i]).ljust(widths[i]) + " |"
    print(line)


# MAIN PROGRAM
current_ec2 = input("Enter current EC2 instance (example t2.large): ")
cpu = float(input("Enter CPU utilization (%): "))

status, recommended = recommend_instance(current_ec2, cpu)

# Table data
table = [
    ["S.No", "Current EC2", "Current CPU", "Status", "Recommended EC2"],
    [1, current_ec2, str(cpu) + "%", status, recommended]
]

# Calculate column width
widths = [max(len(str(row[i])) for row in table) for i in range(len(table[0]))]

print_border(widths)
print_row(table[0], widths)
print_border(widths)

for row in table[1:]:
    print_row(row, widths)

print_border(widths)