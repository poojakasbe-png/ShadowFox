# 1.Die Roll Simulation


import random


NUM_ROLLS = 20
six_count = 0
one_count = 0
double_six_count = 0
previous_roll = 0 
roll_history = [] 

print("--- Simulating",NUM_ROLLS, "Die Rolls ---")


for i in range(NUM_ROLLS):
    current_roll = random.randint(1, 6)
    roll_history.append(current_roll)

  
    if current_roll == 6:
        six_count += 1
    
        if previous_roll == 6:
            double_six_count += 1
    elif current_roll == 1:
        one_count += 1
    previous_roll = current_roll

print("Roll History: ",roll_history)
print("Times rolled a 6: ",six_count)
print("Times rolled a 1: ",one_count)
print("Times rolled two 6s in a row: ",double_six_count)