# Health Clinic BMI and Calorie Calculator


def calculate_bmi(weight_kg, height_m):
    """
    Calculate Body Mass Index (BMI).

    Parameters:
    weight_kg (float): Weight in kilograms
    height_m (float): Height in metres

    Returns:
    float: BMI rounded to one decimal place
    """
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 1)


def bmi_category(bmi):
    """
    Determine BMI health category.

    Parameters:
    bmi (float): Body Mass Index

    Returns:
    str: BMI category
    """
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def daily_calories(weight_kg,
                   height_cm,
                   age,
                   gender="male",
                   activity_level="moderate"):
    """
    Estimate daily calorie needs using the
    Mifflin-St Jeor Equation.

    Parameters:
    weight_kg (float): Weight in kilograms
    height_cm (float): Height in centimetres
    age (int): Age in years
    gender (str): male or female
    activity_level (str):
        sedentary, light, moderate, active

    Returns:
    float: Estimated daily calorie requirement
    """

    # Basal Metabolic Rate (BMR)
    if gender.lower() == "male":
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
    else:
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161

    # Activity multipliers
    activity_factors = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725
    }

    calories = bmr * activity_factors.get(activity_level.lower(), 1.55)

    return round(calories, 0)


def main():
    """
    Collect patient information and display
    a complete health report.
    """

    print("===== HEALTH CLINIC REPORT =====")

    name = input("Patient Name: ")

    weight = float(input("Weight (kg): "))
    height_m = float(input("Height (m): "))
    age = int(input("Age: "))

    gender = input("Gender (male/female): ").lower()

    activity = input(
        "Activity Level "
        "(sedentary/light/moderate/active): "
    ).lower()

    height_cm = height_m * 100

    bmi = calculate_bmi(weight, height_m)

    category = bmi_category(bmi)

    calories = daily_calories(
        weight,
        height_cm,
        age,
        gender,
        activity
    )

    print("===== HEALTH REPORT =====")
    print(f"Patient Name: {name}")
    print(f"BMI: {bmi}")
    print(f"Health Category: {category}")
    print(f"Estimated Daily Calories: {calories:.0f} kcal")


# Run the program
main()
