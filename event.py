
# Technical Event Registration System

def calculate_fee(category, participants):

    if category == "student":
        fee = 200
    elif category == "faculty":
        fee = 500
    elif category == "industry":
        fee = 1000
    else:
        return 0

    return fee * participants


if __name__ == "__main__":

    name = input("Enter participant name: ")

    print("\nRegistration Categories")
    print("1. Student")
    print("2. Faculty")
    print("3. Industry")

    choice = int(input("Select category: "))
    participants = int(input("Enter number of participants: "))

    if choice == 1:
        category = "student"
    elif choice == 2:
        category = "faculty"
    elif choice == 3:
        category = "industry"
    else:
        print("Invalid category")
        exit()

    total = calculate_fee(category, participants)

    print("\n--- Registration Details ---")
    print("Participant Name:", name)
    print("Category:", category)
    print("Number of Participants:", participants)
    print("Total Registration Amount: Rs.", total)
