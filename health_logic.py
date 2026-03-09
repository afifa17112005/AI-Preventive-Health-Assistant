def calculate_bmi(weight_kg, height_m):
    """Calculates BMI and returns BMI and category."""
    if height_m <= 0:
        return 0, "Unknown"
    
    bmi = weight_kg / (height_m ** 2)
    bmi = round(bmi, 1)

    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 25:
        category = "Normal Weight"
    elif 25 <= bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
        
    return bmi, category

def analyze_health(age, weight_kg, height_cm, sleep_hours, exercise_days_per_week, diet_quality):
    """
    Expert heuristic engine to calculate health score and generate tailored recommendations.
    Provides actionable insights.
    """
    height_m = height_cm / 100.0
    bmi, bmi_category = calculate_bmi(weight_kg, height_m)
    
    score = 100
    insights = []
    recommendations = []
    
    # 1. BMI Assessment
    if bmi_category == "Underweight":
        score -= 10
        insights.append("Your BMI indicates you are underweight.")
        recommendations.append("Consider consulting a nutritionist to establish a calorie-surplus diet rich in proteins and healthy fats.")
    elif bmi_category == "Overweight":
        score -= 10
        insights.append("Your BMI is in the overweight range.")
        recommendations.append("Incorporate more cardiovascular exercises and monitor your daily caloric intake to achieve a healthy weight.")
    elif bmi_category == "Obese":
        score -= 20
        insights.append("Your BMI indicates obesity, which increases the risk of metabolic and cardiovascular diseases.")
        recommendations.append("Highly recommend scheduling a consultation with a healthcare provider to create a structured weight management plan.")
    else:
        insights.append("You maintain a healthy weight.")

    # 2. Sleep Assessment
    if sleep_hours < 5:
        score -= 20
        insights.append("You are severely sleep-deprived.")
        recommendations.append("Severe sleep deprivation impacts cognitive function and immunity. Aim for at least 7 hours by establishing a consistent bedtime routine and minimizing screen time before bed.")
    elif sleep_hours < 7:
        score -= 10
        insights.append("Your sleep duration is below the recommended 7-9 hours.")
        recommendations.append("Try to go to bed 30-60 minutes earlier. Keep your bedroom cool, dark, and quiet to improve sleep quality.")
    elif sleep_hours > 10:
        score -= 5
        insights.append("You are sleeping more than typically recommended for adults.")
        recommendations.append("Oversleeping occasionally is fine, but if it is consistent, make sure it's not a sign of underlying fatigue or poor sleep quality.")
    else:
        insights.append("You are getting optimal hours of sleep.")

    # 3. Exercise Assessment
    if exercise_days_per_week == 0:
        score -= 20
        insights.append("You are currently leading a sedentary lifestyle.")
        recommendations.append("Start with light activities like a 15-minute daily walk. Gradually increase the duration and intensity as your stamina builds.")
    elif exercise_days_per_week < 3:
        score -= 10
        insights.append("Your physical activity level is low.")
        recommendations.append("Aim for at least 150 minutes of moderate aerobic activity or 75 minutes of vigorous activity per week. Try adding two more exercise sessions.")
    elif exercise_days_per_week > 5:
        insights.append("You have an excellent, highly active routine.")
        recommendations.append("Ensure you are taking adequate rest days to allow for muscle recovery and prevent overtraining.")
    else:
        insights.append("You have a good, balanced exercise routine.")

    # 4. Diet Quality
    if diet_quality == "Poor (Fast food, high sugar)":
        score -= 20
        insights.append("Your diet consists of highly processed foods and sugars.")
        recommendations.append("Reduce intake of sugary drinks and fast food. Start by swapping one processed meal a day with a whole-food choice like a salad or lean protein.")
    elif diet_quality == "Average (Some veggies, occasional junk food)":
        score -= 10
        insights.append("Your diet is average, with room for improvement in micronutrient intake.")
        recommendations.append("Try to incorporate more leafy greens, fruits, and lean proteins, and limit your junk food intake to weekends or specific cheat meals.")
    elif diet_quality == "Good (Balanced macronutrients)":
        insights.append("You maintain a solid, balanced diet.")
    elif diet_quality == "Excellent (Whole foods, primarily plant-based/lean meats)":
        insights.append("Your diet is excellent and rich in essential nutrients.")
    
    # 5. Age-Specific Considerations
    if age > 50 and exercise_days_per_week < 3:
        recommendations.append("At your age, strength training and flexibility exercises (like yoga or Pilates) are crucial to maintain bone density and joint health.")
    if age > 40 and diet_quality in ["Poor (Fast food, high sugar)", "Average (Some veggies, occasional junk food)"]:
        recommendations.append("Consider scheduling routine blood work (cholesterol, blood glucose) as metabolic rate often naturally declines after 40.")

    # Enforce score bounds
    score = max(0, min(100, score))
    
    return {
        "score": score,
        "bmi": bmi,
        "bmi_category": bmi_category,
        "insights": insights,
        "recommendations": recommendations
    }
