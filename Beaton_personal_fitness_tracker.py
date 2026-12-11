#I attempted the base level
#
# Results:
# Run 1 (Low, Moderate and High intensity tests):
#   Welcome to the Personal Fitness Tracker!
#   You will log 3 workouts.
#
#   --- Workout 1 ---
#   Workout name: Yoga
#   Duration (minutes): 45
#   Calories burned: 180
#   Result: Yoga | 45 min | 180 cal | 4.0 cal/min | Intensity: Low
#
#   --- Workout 2 ---
#   Workout name: Cycling
#   Duration (minutes): 40
#   Calories burned: 300
#   Result: Cycling | 40 min | 300 cal | 7.5 cal/min | Intensity: Moderate
#
#   --- Workout 3 ---
#   Workout name: Running
#   Duration (minutes): 30
#   Calories burned: 320
#   Result: Running | 30 min | 320 cal | 10.7 cal/min | Intensity: High
#
#   All workouts logged. Great job staying active!
#
#Run 2 (Boundary tests: exactly 5.0 and exactly 10.0, plus one extra workout):
#   Welcome to the Personal Fitness Tracker!
#   You will log 3 workouts.
#
#   --- Workout 1 ---
#   Workout name: Brisk Walk
#   Duration (minutes): 50
#   Calories burned: 250
#   Result: Brisk Walk | 50 min | 250 cal | 5.0 cal/min | Intensity: Moderate
#
#   --- Workout 2 ---
#   Workout name: Jump Rope
#   Duration (minutes): 20
#   Calories burned: 200
#   Result: Jump Rope | 20 min | 200 cal | 10.0 cal/min | Intensity: High
#
#   --- Workout 3 ---
#   Workout name: Stretching
#   Duration (minutes): 30
#   Calories burned: 60
#   Result: Stretching | 30 min | 60 cal | 2.0 cal/min | Intensity: Low
#
#All workouts logged. Great job staying active!


#function 1: work out how many calories were burned per minute
def calories_per_minute(calories, duration):
    rate = calories / duration
    return round(rate, 1)


#function 2: turn a calories per minute rate into intensity 
def get_intensity(rate):
    if rate < 5.0:
        intensity = "Low"
    elif rate < 10.0:
        intensity = "Moderate"
    else:
        intensity = "High"
    return intensity


#user intro 
print("Welcome to the Personal Fitness Tracker!")
print("You will log 3 workouts.")

for workout_number in range(1, 4):
    print()
    print(f"--- Workout {workout_number} ---")
    workout_name = input("Workout name: ").strip()
    duration = int(input("Duration (minutes): "))
    calories = int(input("Calories burned: "))

    #list for storing the workout data
    workout = [workout_name, duration, calories]

    #printing summary of the workout
    rate = calories_per_minute(workout[2], workout[1])
    intensity = get_intensity(rate)
    print(f"Result: {workout[0]} | {workout[1]} min | {workout[2]} cal | {rate} cal/min | Intensity: {intensity}")

# Step 4: Closing message
print()
print("All workouts logged. Great job staying active!")
