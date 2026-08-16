"""
CultureFit AI
AI-Powered Fashion Recommendation System
Author: Mohanraj M
Version: 1.0
"""

def get_user_input():
    print("=" * 60)
    print("                 CULTUREFIT AI")
    print("       AI-Powered Fashion Recommendation System")
    print("=" * 60)

    country = input("Enter Country: ").strip()
    gender = input("Enter Gender (Male/Female): ").strip().lower()
    skin = input("Enter Skin Tone (Fair/Wheatish/Dark): ").strip().lower()
    culture = input("Enter Culture (Tamil/Kerala/Other): ").strip().lower()
    occasion = input(
        "Enter Occasion (Casual/Formal/Wedding/Festival): "
    ).strip().lower()

    return country, gender, skin, culture, occasion


def validate_input(gender, skin, culture, occasion):
    valid_genders = ["male", "female"]
    valid_skin_tones = ["fair", "wheatish", "dark"]
    valid_cultures = ["tamil", "kerala", "other"]
    valid_occasions = ["casual", "formal", "wedding", "festival"]

    if gender not in valid_genders:
        return False, "Please enter Male or Female."
    if skin not in valid_skin_tones:
        return False, "Please enter Fair, Wheatish, or Dark."
    if culture not in valid_cultures:
        return False, "Please enter Tamil, Kerala, or Other."
    if occasion not in valid_occasions:
        return False, "Please enter Casual, Formal, Wedding, or Festival."

    return True, ""


def generate_recommendation(gender, skin, culture, occasion):
    outfit = ""
    color = ""
    score = 80

    if gender == "male":
        if occasion == "wedding":
            if culture == "tamil":
                outfit = "Cream Sherwani with Maroon Dupatta"
                color = "Cream + Maroon + Gold"
                score = 97
            elif culture == "kerala":
                outfit = "Traditional White Mundu with Shirt"
                color = "White + Gold"
                score = 96
            else:
                outfit = "Classic Sherwani"
                color = "Royal Blue + Gold"
                score = 94

        elif occasion == "formal":
            outfit = "Navy Blue Suit"
            color = "Navy Blue + White"
            score = 92

        elif occasion == "festival":
            outfit = "Traditional Kurta"
            color = "Mustard + White"
            score = 90

        else:
            outfit = "T-Shirt with Jeans"
            color = "Sky Blue + Black"
            score = 88

    else:
        if occasion == "wedding":
            if culture == "tamil":
                outfit = "Kanchipuram Silk Saree"
                color = "Red + Gold"
                score = 98
            elif culture == "kerala":
                outfit = "Kasavu Saree"
                color = "White + Gold"
                score = 97
            else:
                outfit = "Designer Saree"
                color = "Maroon + Gold"
                score = 95

        elif occasion == "formal":
            outfit = "Blazer with Trousers"
            color = "Black + White"
            score = 91

        elif occasion == "festival":
            outfit = "Salwar Suit"
            color = "Pink + Cream"
            score = 90

        else:
            outfit = "Top with Jeans"
            color = "Lavender + White"
            score = 87

    if skin == "fair":
        color += " | Pastel Shades"
        score += 1
    elif skin == "wheatish":
        color += " | Earthy Shades"
        score += 2
    elif skin == "dark":
        color += " | Bright Contrast Colors"
        score += 3

    return outfit, color, min(score, 100)


def generate_explanation(country, culture, skin, occasion):
    return f"""
The recommendation is generated using:

✓ Country    : {country}
✓ Culture    : {culture.title()}
✓ Skin Tone  : {skin.title()}
✓ Occasion   : {occasion.title()}

The system selected this outfit based on cultural preferences,
occasion suitability, and skin-tone compatible color suggestions.
"""


def display_result(country, culture, skin, occasion,
                   outfit, color, score, explanation):
    print("\n" + "=" * 60)
    print("             AI FASHION RECOMMENDATION")
    print("=" * 60)

    print(f"Country              : {country}")
    print(f"Culture              : {culture.title()}")
    print(f"Skin Tone            : {skin.title()}")
    print(f"Occasion             : {occasion.title()}")

    print("\nRecommended Outfit   :", outfit)
    print("Best Color Combo     :", color)
    print(f"\nFashion Score        : {score}/100")

    print("\nWhy this Recommendation?")
    print(explanation)

    print("Recommended Stores")
    print("------------------------")
    print("1. Myntra")
    print("2. AJIO")
    print("3. Amazon")
    print("4. Flipkart")

    print("\n" + "=" * 60)
    print("       Thank you for using CultureFit AI!")
    print("=" * 60)


def main():
    country, gender, skin, culture, occasion = get_user_input()

    valid, error_message = validate_input(
        gender, skin, culture, occasion
    )

    if not valid:
        print("\nInvalid Input!")
        print("Reason:", error_message)
        return

    outfit, color, score = generate_recommendation(
        gender, skin, culture, occasion
    )

    explanation = generate_explanation(
        country, culture, skin, occasion
    )

    display_result(
        country, culture, skin, occasion,
        outfit, color, score, explanation
    )


if __name__ == "__main__":
    main()
