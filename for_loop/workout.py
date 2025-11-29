# 2. Jumping jack workout routine

total_jacks=100
jacks_per_set=10
num_sets=total_jacks//jacks_per_set
jacks_completed=0

for i in range(1,num_sets+1):
    jacks_completed+=jacks_per_set
    print("Set : ",i)
    print("completed jumping jacks: ",jacks_per_set)
    print("Total completed so far : ",jacks_completed)


    if jacks_completed==total_jacks:
        break
    while True:
        
        tired_input = input("Are you tired? (yes/y or no/n): ").strip().lower()
        
        if tired_input in ["yes", "y"]:
            
            skip_input = input("Do you want to skip the remaining sets? (yes/y or no/n): ").strip().lower()
            
            if skip_input in ["yes", "y"]:
                print("\nWorkout stopped early.")
                print("You completed a total of jumping jacks: ",jacks_completed)
                exit()

            elif skip_input in ["no", "n"]:
                
                break 
            
            else:
                print("Invalid input. Please answer yes/no.")

        elif tired_input in ["no", "n"]:
            
            jacks_remaining = total_jacks - jacks_completed
            print("Great!",jacks_remaining,"jumping jacks are remaining.")
            break 

        else:
            
            print("Invalid input. Please answer yes/y or no/n.")

if jacks_completed == total_jacks:
    print("--- Congratulations! ---")
    print(f"You completed the workout, a total of", total_jacks ,"jumping jacks.")

