import random
import string

def generate_password():

    uppercase = random.choice(string.ascii_uppercase)
    lowercase = random.choice(string.ascii_lowercase)

    numbers = random.sample(string.digits, 2)

    special = random.choice("!@#$%&*")

    remaining_chars = list(
        set(string.ascii_letters + string.digits + "!@#$%&*") 
        - set(uppercase + lowercase + special + "".join(numbers))
    )

    remaining = random.sample(remaining_chars, 16 - 5)

    password_list = [uppercase, lowercase, special] + numbers + remaining

    random.shuffle(password_list)

    password = "".join(password_list)

    return password


password = generate_password()
print("Generated Password:", password)