notes = []

while True:
    print("\n1. Add Note\n2. View Notes\n3. Delete All Notes\n4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        note = input("Enter note: ")
        notes.append(note)
        print("Note added successfully!")

    elif choice == "2":
        if not notes:
            print("No notes available.")
        else:
            print("\nYour Notes:")
            for i, n in enumerate(notes, start=1):
                print(f"{i}. {n}")

    elif choice == "3":
        confirm = input("Are you sure you want to delete all notes? (yes/no): ")
        if confirm.lower() == "yes":
            notes.clear()
            print("All notes deleted!")
        else:
            print("Deletion cancelled.")

    elif choice == "4":
        print("Exiting app...")
        break

    else:
        print("Invalid choice")