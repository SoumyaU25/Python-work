import re


def validate_ip(ip):
    parts = ip.split(".")

    if len(parts) != 4:
        return "Invalid IP: IPv4 address must contain 4 octets."

    for p in parts:
        if not p.isdigit():
            return "Invalid IP: Each octet must be a number."

        num = int(p)

        if num < 0 or num > 255:
            return "Invalid IP: Each octet must be between 0 and 255."

    return "Valid IPv4 address."



def validate_email(email):
    pattern = r'^[a-z0-9._%+-]+@gmail\.com$'

    if not email.endswith("@gmail.com"):
        return "Invalid Email: It must contain '@gmail.com'."

    if re.match(pattern, email):
        return "Valid Gmail address."
    else:
        return "Invalid Email: Username can contain only lowercase letters, numbers, and . _ % + - symbols."



ip = input("Enter an IPv4 address: ")
email = input("Enter a Gmail address: ")

print(validate_ip(ip))
print(validate_email(email))