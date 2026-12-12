 
DATA_FILE = "admission.txt"


def load_applications():
    applications = []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 4:
                    app_id, name, course, rank = parts

                    try:
                        applications.append({
                            "app_id": app_id,
                            "name": name,
                            "course": course,
                            "rank": int(rank)
                        })
                    except ValueError:
                        print("Warning: Invalid rank record skipped.")

    except FileNotFoundError:
        with open(DATA_FILE, "w", encoding="utf-8"):
            pass

    return applications


def save_applications(applications):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        for app in applications:
            file.write(
                f"{app['app_id']}|{app['name']}|"
                f"{app['course']}|{app['rank']}\n"
            )


def add_application(applications, application, undo_stack):
    for app in applications:
        if app["app_id"].lower() == application["app_id"].lower():
            print("Error: Application ID already exists.")
            return False

    applications.append(application)
    undo_stack.append(("ADD", application.copy()))

    save_applications(applications)
    return True


def remove_application(applications, app_id, undo_stack):
    for index, app in enumerate(applications):
        if app["app_id"].lower() == app_id.lower():

            removed = applications.pop(index)

            undo_stack.append(("REMOVE", removed.copy()))

            save_applications(applications)
            return True

    print("Error: Application ID not found.")
    return False


def undo_last_action(applications, undo_stack):

    if not undo_stack:
        return "Nothing to undo. The action history is empty."

    action, application = undo_stack.pop()

    if action == "ADD":

        applications[:] = [
            app for app in applications
            if app["app_id"] != application["app_id"]
        ]

        save_applications(applications)

        return (
            f"Undo successful: Added application "
            f"{application['app_id']} was removed."
        )

    elif action == "REMOVE":

        applications.append(application)

        save_applications(applications)

        return (
            f"Undo successful: Removed application "
            f"{application['app_id']} was restored."
        )

    return "Error: Unknown action."


def show_applications(applications):

    if not applications:
        print("No admission applications available.")
        return

    print("\nID       NAME                 COURSE          RANK")
    print("-" * 55)

    for app in applications:
        print(
            f"{app['app_id']:<8} "
            f"{app['name']:<20} "
            f"{app['course']:<15} "
            f"{app['rank']}"
        )


def show_history(undo_stack):

    if not undo_stack:
        print("No previous actions available.")
        return

    print("\nACTION HISTORY (latest action first)")

    for number, (action, app) in enumerate(
        reversed(undo_stack), start=1
    ):
        print(
            f"{number}. {action} application "
            f"{app['app_id']} - {app['name']}"
        )
