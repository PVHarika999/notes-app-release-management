notes = []

while True:
    print("\n1. Add Note\n2. View Notes\n3. Delete Notes\n4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        note = input("Enter note: ")
        notes.append(note)

    elif choice == "2":
        print("\nYour Notes:")
        for n in notes:
            print("-", n)

    elif choice == "3":
        notes.clear()
        print("All notes deleted!")

    elif choice == "4":
        break

    else:
        print("Invalid choice")