
# write a program to check if a candidate can vote

name_of_candidate = input("What's your name?: ").upper()
age_of_candidate = int(input("How old are you?: "))

# calculate how many years are left before voting age
years_to_come = 18 - age_of_candidate

print("\n-----------------------------\n")
print("Welcome to the voting platform " + name_of_candidate)

# let's check if the candidate can vote
if age_of_candidate >= 18:
    print(name_of_candidate, "You are eligible to vote")
    print("You are", age_of_candidate, "years old")

# check if the candidate is below 18
elif age_of_candidate < 18:
    print(name_of_candidate, "You are NOT eligible to vote")
    print("You are", age_of_candidate, "years old")
    print("You can vote in", years_to_come, "years")

else:
    print("Invalid age")
