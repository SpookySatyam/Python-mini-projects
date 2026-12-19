
event = input("What was the event or occasion? ")
cost = float(input("How much was it? "))

service_charge = float(
    input("Was there a tip or service charge? Enter percentage: ").strip("%")
)

group_size = int(input("How many people were in your group? "))

if cost < 0 or service_charge < 0 or group_size <= 0:
    print("Invalid input! Please enter valid values.")

else:
    service_total = cost * service_charge / 100
    grand_total = cost + service_total
    total_per_person = grand_total / group_size

    print("Welcome to PayUp!")
    print()
    print(f"Here's the breakdown for {event}")
    print()
    print(f"Cost: {cost:.2f}")
    print(f"Service charge: {service_total:.2f}")
    print(f"Group size: {group_size}")
    print(f"Grand total: {grand_total:.2f}")
    print(f"Each person must PayUp: {total_per_person:.2f}")
