 
from undo import (
    load_applications,
    add_application,
    remove_application,
    undo_last_action,
    show_applications,
    show_history
)


def read_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Error: This field cannot be empty.")


def read_rank():
    while True:
        try:
            rank = int(input("Enter entrance rank: "))

            if rank > 0:
                return rank

            print("Error: Rank must be a positive number.")

        except ValueError:
            print("Error: Please enter numbers only.")


def main():
    applications = load_applications()
    undo_stack = []

    while True:
        print("\n===== ADMISSION UNDO SYSTEM =====")
        print("1. Add application")
        print("2. Remove application")
        print("3. View applications")
        print("4. Undo last action")
        print("5. Show action history")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            app_id = read_text("Enter application ID: ")
            name = read_text("Enter applicant name: ")
            course = read_text("Enter course/branch: ")
            rank = read_rank()

            application = {
                "app_id": app_id,
                "name": name,
                "course": course,
                "rank": rank
            }

            if add_application(applications, application, undo_stack):
                print("Success: Application added.")

        elif choice == "2":
            app_id = read_text("Enter application ID to remove: ")

            if remove_application(applications, app_id, undo_stack):
                print("Success: Application removed.")

        elif choice == "3":
            show_applications(applications)

        elif choice == "4":
            message = undo_last_action(applications, undo_stack)
            print(message)

        elif choice == "5":
            show_history(undo_stack)
    

        elif choice == "6":
            print("Thank you. Admission Undo System closed.")
            break

        else:
            print("Error: Invalid menu choice. Select 1 to 6.")


if __name__ == "__main__":
    main()

