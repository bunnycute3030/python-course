import keyword
name=input("enter your name:")
birthday=input("enter your birthday:")
goal_wish=input("enter your wish/goal:")

print("Generating your birthday plan", end="...")
print("Done!")

print("««YOUR BIRTHDAY PLAN»»")

print("Name:", name, "\nBirthday:", birthday, "\nGoal/wish:", goal_wish)

print("Python reserved keywords:")
print(keyword.kwlist)