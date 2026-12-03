
# Trotro fare Estimator

# Passenger information
Passenger_name = input("Passenger name: ")

# Input distance in kilometre
distance = float(input("Enter distance in km: "))

# Calculate base fare based on distance
if distance <= 5:
    fare = 10
elif distance <= 10:
    fare = 15
else:
    fare = 15 + (distance - 10) * 2

# Checking for peak time
peak_time = input("Is it peak time? (yes/no): ").lower()

if peak_time == "yes" or peak_time == "no":

    if peak_time == "yes":
        fare = fare + 5
        print("Peak-time charge added: GH₵5")

    # Check whether the passenger is a student
    student = input("Are you a student? (yes/no): ").lower()

    if student == "yes" or student == "no":

        if student == "yes":
            discount = fare * 0.50
            fare = fare - discount
            print("Student discount applied: 10%")

        else:
            print("No student discount applied.")

        # Final fare
        print("Passenger:", Passenger_name)
        print("Distance:", distance, "km")
        print("Final fare: GH₵", fare)



            
       
