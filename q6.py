# Function to read CSV file
def read_csv(file_name):
    data = []

    with open(file_name, "r") as file:
        for line in file:
            row = line.strip().split(",")
            data.append(row)

    return data


# Function to calculate column widths
def get_column_widths(data):

    num_cols = len(data[0])
    widths = [0] * num_cols

    for row in data:
        for i in range(num_cols):
            widths[i] = max(widths[i], len(row[i]))

    return widths


# Function to print border
def print_border(widths):

    border = "+"
    for width in widths:
        border += "-" * (width + 2) + "+"
    print(border)


# Function to print rows
def print_row(row, widths):

    line = "|"
    for i in range(len(row)):
        line += " " + row[i].ljust(widths[i]) + " |"
    print(line)


# Main program
file_name = input("Enter CSV file name: ")

data = read_csv(file_name)

widths = get_column_widths(data)

print_border(widths)
print_row(data[0], widths)  # header
print_border(widths)

for row in data[1:]:
    print_row(row, widths)

print_border(widths)