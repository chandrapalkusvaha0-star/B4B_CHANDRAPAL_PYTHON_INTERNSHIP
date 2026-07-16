class OutOfRangeError(Exception):
    pass

while True:
    try:
        num = int(input("Enter a number between 1 and 10: "))
        if not 1 <= num <= 10:
            raise OutOfRangeError
    except ValueError:
        print("Error: Please enter a numeric value")
    except OutOfRangeError:
        print("Error: Number must be between 1 and 10")
    else:
        print("Valid number entered:", num)
        break