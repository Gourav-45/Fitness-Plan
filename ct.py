
import json
from datetime import date, timedelta

FILE_NAME = "calorie_data.json"

# Load data
try:
    with open(FILE_NAME, "r") as f:
        data = json.load(f)
except FileNotFoundError:
    data = {}

def save_data():
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

def add_or_edit_day(day):
    foods = []
    totals = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}

    print("\nEnter foods (type 'done' to finish)\n")

    while True:
        food = input("Food name (or 'done'): ").strip()
        if food.lower() == "done":
            break

        try:
            calories = float(input("Calories (kcal): "))
            protein = float(input("Protein (g): "))
            carbs = float(input("Carbs (g): "))
            fat = float(input("Fat (g): "))
        except ValueError:
            print("❌ Enter numbers only\n")
            continue

        foods.append({
            "food": food,
            "calories": calories,
            "protein": protein,
            "carbs": carbs,
            "fat": fat
        })

        totals["calories"] += calories
        totals["protein"] += protein
        totals["carbs"] += carbs
        totals["fat"] += fat

        print("✅ Added\n")

    data[day] = {
        "foods": foods,
        "totals": totals
    }

    save_data()
    print(f"\n💾 Saved for {day}")
    print_summary(totals)

def view_day(day):
    if day not in data:
        print("❌ No data for this day\n")
        return

    print(f"\n📅 {day}")
    for f in data[day]["foods"]:
        print(f"- {f['food']} | {f['calories']} kcal | P:{f['protein']} C:{f['carbs']} F:{f['fat']}")

    print_summary(data[day]["totals"])

def print_summary(t):
    print("---------------------")
    print(f"Calories: {t['calories']} kcal")
    print(f"Protein:  {t['protein']} g")
    print(f"Carbs:    {t['carbs']} g")
    print(f"Fat:      {t['fat']} g\n")

def weekly_summary():
    today = date.today()
    week_start = today - timedelta(days=6)

    total = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}
    days_found = 0

    for i in range(7):
        day = str(week_start + timedelta(days=i))
        if day in data:
            days_found += 1
            for key in total:
                total[key] += data[day]["totals"][key]

    if days_found == 0:
        print("❌ No data for this week\n")
        return

    print("\n📊 WEEKLY SUMMARY (Last 7 Days)")
    print(f"Days logged: {days_found}")
    print("---------------------")
    print(f"Avg Calories: {round(total['calories']/days_found)} kcal")
    print(f"Avg Protein:  {round(total['protein']/days_found)} g")
    print(f"Avg Carbs:    {round(total['carbs']/days_found)} g")
    print(f"Avg Fat:      {round(total['fat']/days_found)} g\n")

def main():
    while True:
        print("\n===== CALORIE & MACRO TRACKER =====")
        print("1. Add / Edit today")
        print("2. View a day")
        print("3. Edit a specific day")
        print("4. Weekly summary")
        print("5. Exit")

        choice = input("Choose (1-5): ")
        today = str(date.today())

        if choice == "1":
            add_or_edit_day(today)
        elif choice == "2":
            view_day(input("Enter date (YYYY-MM-DD): "))
        elif choice == "3":
            add_or_edit_day(input("Enter date (YYYY-MM-DD): "))
        elif choice == "4":
            weekly_summary()
        elif choice == "5":
            print("👋 Done. Stay disciplined 💪")
            break
        else:
            print("❌ Invalid option")

main()
