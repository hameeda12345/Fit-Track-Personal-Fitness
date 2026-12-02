
print("=======================")
print("Fit-Track-Personal-Fitness")
print("=======================")

NoOfDays = int(input("Enter the number of days you want to track: "))

Fitness_List = []

# Collect fitness details
for i in range(NoOfDays):

    print("\n========== DAY", i + 1, "==========")

    Date = input("Enter the date: ")
    Daily_activity = input("Enter the daily activity: ")
    Workout_name = input("Enter the workout name: ")
    Workout_duration = float(input("Enter the workout duration: "))
    Total_steps = int(input("Enter the total steps: "))
    Calories_burned = float(input("Enter the calories burned: "))
    Sleep_hours = float(input("Enter the sleep hours: "))

    # Store daily details in a list
    fitness = [
        Date,
        Daily_activity,
        Workout_name,
        Workout_duration,
        Total_steps,
        Calories_burned,
        Sleep_hours
    ]

    Fitness_List.append(fitness)


# Display all fitness records
print("\n========== FITNESS RECORDS ==========")

for fitness in Fitness_List:

    print("\nDate:", fitness[0])
    print("Daily Activity:", fitness[1])
    print("Workout Name:", fitness[2])
    print("Workout Duration:", fitness[3])
    print("Total Steps:", fitness[4])
    print("Calories Burned:", fitness[5])
    print("Sleep Hours:", fitness[6])
    print("-----------------------------")


print("\nFitness tracking completed successfully!")


