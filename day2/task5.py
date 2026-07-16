# Values received as strings
height_cm = "175"
weight_kg = "68.5"

# 1. Convert to correct numeric types
height_cm = int(height_cm)      # cm is whole number
weight_kg = float(weight_kg)    # kg has decimal

# 2. Convert height to meters
height_m = height_cm / 100

# 3. Calculate BMI
bmi = weight_kg / (height_m * height_m)

# 4. Print result, rounded to 2 decimals
print("BMI:", round(bmi, 2))