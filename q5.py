import os
import hashlib
import shutil

# Function to calculate SHA256 checksum
def calculate_checksum(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


# Function to scan directory
def find_duplicates(directory, min_size):

    checksums = {}
    duplicates = {}

    for root, dirs, files in os.walk(directory):

        for file in files:

            file_path = os.path.join(root, file)

            if os.path.getsize(file_path) < min_size:
                continue

            checksum = calculate_checksum(file_path)

            if checksum in checksums:
                duplicates.setdefault(checksum, []).append(file_path)
            else:
                checksums[checksum] = file_path

    return checksums, duplicates


# Main program
directory = input("Enter directory to scan: ")
min_size_mb = int(input("Enter minimum file size (MB): "))
min_size = min_size_mb * 1024 * 1024

checksums, duplicates = find_duplicates(directory, min_size)

print("\nDuplicate Files Found:\n")

for checksum, files in duplicates.items():
    print("Checksum:", checksum)
    for file in files:
        print("Duplicate:", file)
    print()


# Report generation
with open("duplicate_report.txt", "w") as report:

    for checksum, files in duplicates.items():
        report.write(f"Checksum: {checksum}\n")
        for file in files:
            report.write(f"{file}\n")
        report.write("\n")

print("Report saved as duplicate_report.txt")


# Delete or move duplicates
action = input("Do you want to delete or move duplicates? (delete/move/skip): ")

if action == "delete":
    for files in duplicates.values():
        for file in files:
            os.remove(file)
            print("Deleted:", file)

elif action == "move":
    target = input("Enter destination folder: ")
    os.makedirs(target, exist_ok=True)

    for files in duplicates.values():
        for file in files:
            shutil.move(file, target)
            print("Moved:", file)

else:
    print("No action taken.")