
CAPACITY = 350
remaining_seats = CAPACITY

total_bookings = 0
tickets_sold = 0
rejected_bookings = 0

print("=== MOVIE THEATRE BOOKING SYSTEM (12+ ONLY) ===
")

while True:
    print(f"Remaining seats: {remaining_seats}")
    tickets = int(input("Enter number of tickets (1-15) or 0 to exit: "))

    if tickets == 0:
        print("
Booking system closed by user.
")
        break

    if tickets < 1 or tickets > 15:
        print("INVALID INPUT — You can only book 1 to 15 tickets.
")
        continue

    if tickets > remaining_seats:
        print("BOOKING REJECTED — Not enough seats available.
")
        rejected_bookings += 1
        continue

    ages = []
    print("
Enter ages:")
    for i in range(tickets):
        age = int(input(f"Person {i+1} age: "))
        ages.append(age)

    underage = any(age < 12 for age in ages)

    if underage:
        print("
BOOKING REJECTED — Age restriction (12+ only).
")
        rejected_bookings += 1
        continue

    remaining_seats -= tickets
    tickets_sold += tickets
    total_bookings += 1

    print(f"
BOOKING CONFIRMED — {tickets} tickets booked!
")

    if remaining_seats == 0:
        print("THEATRE IS NOW FULL!
")
        break

print("===== FINAL REPORT =====")
print(f"Total Successful Bookings : {total_bookings}")
print(f"Total Tickets Sold        : {tickets_sold}")
print(f"Rejected Bookings         : {rejected_bookings}")
print(f"Remaining Seats           : {remaining_seats}")
print("=========================")

