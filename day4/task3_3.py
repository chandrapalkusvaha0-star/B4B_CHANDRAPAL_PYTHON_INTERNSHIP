class InvalidAgeError(Exception):
    pass

def register_user(age):
    try:
        if age < 0 or age > 120:
            raise InvalidAgeError(f"Invalid age {age}. Age must be between 0 and 120.")
        print(f"User registered with age {age}")
    except InvalidAgeError as e:
        print("Error:", e)

register_user(25)
register_user(150)