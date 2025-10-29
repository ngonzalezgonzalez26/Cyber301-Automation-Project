# Cilantro Soap Debate Program

print("Welcome to the Cilantro Soap Debate.")
print("Let's see which side you are on.")

print("\nHow does cilantro taste to you?")
print("1. Fresh and delicious")
print("2. Like soap")
print("3. I have never tried it")

choice = input("Enter 1, 2, or 3: ")

if choice == "1":
    print("\nYou think cilantro tastes fresh and delicious.")
    print("You are part of the group that enjoys its strong flavor.")
    print("Try using cilantro in tacos, salads, or fresh salsa.")

elif choice == "2":
    print("\nYou think cilantro tastes like soap.")
    print("You are not alone. Some people have a gene that makes it taste that way.")
    print("You might prefer dishes that use parsley or basil instead.")

elif choice == "3":
    print("\nYou have never tried cilantro.")
    print("Maybe start with a small amount in a mild dish like rice or soup.")
    print("Then you can decide for yourself if it tastes fresh or like soap.")

else:
    print("\nInvalid choice. Please enter 1, 2, or 3 next time.")

print("\nThanks for joining the Cilantro Soap Debate.")
