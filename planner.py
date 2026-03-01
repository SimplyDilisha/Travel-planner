def hotel(budget_per_day):
    if budget_per_day < 1000:
        return "Budget Hotel / Hostel"
    elif budget_per_day < 1500:
        return "3-Star Hotel"
    else:
        return "Luxury Hotel"


def transport(total_budget):
    if total_budget <= 5000:
        return "Bus / Train"
    elif total_budget <= 20000:
        return "Train / Economical Flight"
    else:
        return "Flight"


def day_plan(days):
    for i in range(1, days + 1):

        print(f"\nDay {i}")

        if i == 1:
            print("  Morning  : Arrival & Hotel Check-in")
            print("  Afternoon: Relax + Nearby Exploration")
            print("  Evening  : Local Market Visit & Dinner")

        elif i == days:
            print("  Morning  : Breakfast & Packing")
            print("  Afternoon: Shopping / Souvenir Collection")
            print("  Evening  : Departure")

        else:
            print("  Morning  : Visit Major Tourist Attractions")
            print("  Afternoon: Lunch + Rest + Museum / Fort / Park Visit")
            print("  Evening  : Explore Local Street Food")


print("----------------------------")
print("Your Travel Planner")
print("----------------------------")

city = input("Enter the city you want to travel: ")
total_budget = int(input("Enter the budget for your travel: "))
days = int(input("Enter the number of days of travel: "))

budget_per_day = total_budget / days

hotel_type = hotel(budget_per_day)
travel_option = transport(total_budget)

print("\n📌 Travel Summary")
print("City:", city)
print("Hotel Type:", hotel_type)
print("Transport:", travel_option)

day_plan(days)

print("\n----------------------------")