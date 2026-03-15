import subprocess
import logging

# Setup logging
logging.basicConfig(
    filename="update_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(message)s"
)


# Function to check updates
def check_updates():

    print("Checking for available updates...\n")

    result = subprocess.run(
        ["apt", "list", "--upgradable"],
        capture_output=True,
        text=True
    )

    lines = result.stdout.split("\n")[1:]

    packages = []

    for line in lines:
        if line.strip():
            package = line.split("/")[0]
            packages.append(package)

    return packages


# Function to install packages
def install_packages(package_list):

    for pkg in package_list:

        print(f"Updating {pkg} ...")

        result = subprocess.run(
            ["sudo", "apt", "install", "-y", pkg],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            print(f"ERROR installing {pkg}")
            logging.error(f"Failed to install {pkg}: {result.stderr}")
        else:
            print(f"{pkg} updated successfully")


# MAIN PROGRAM
packages = check_updates()

if not packages:
    print("No updates available.")
    exit()

print("\nAvailable Updates:\n")

for i, pkg in enumerate(packages):
    print(f"{i} -> {pkg}")

print("\nOptions:")
print("1. Update ALL packages")
print("2. Update specific package")

choice = input("Enter choice: ")

if choice == "1":

    install_packages(packages)

elif choice == "2":

    index = int(input("Enter package index number: "))

    if 0 <= index < len(packages):
        install_packages([packages[index]])
    else:
        print("Invalid index")

else:
    print("Invalid choice")