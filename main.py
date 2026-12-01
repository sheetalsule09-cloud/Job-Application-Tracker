"""Command-line Job Application Tracker."""

from database import (
    add_application,
    create_table,
    delete_application,
    get_application_stats,
    search_applications,
    update_application_status,
    view_applications,
)

STATUSES = ("Applied", "Interview", "Selected", "Rejected", "On Hold")


def show_menu():
    print("\n" + "=" * 48)
    print("           JOB APPLICATION TRACKER")
    print("=" * 48)
    print("1. Add application")
    print("2. View all applications")
    print("3. Search by company")
    print("4. Update application status")
    print("5. Delete application")
    print("6. View application summary")
    print("7. Exit")
    print("-" * 48)


def choose_status():
    print("\nAvailable statuses:")
    for number, status in enumerate(STATUSES, start=1):
        print(f"{number}. {status}")
    while True:
        choice = input("Choose status number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(STATUSES):
            return STATUSES[int(choice) - 1]
        print("Please enter a valid status number.")


def read_application_id():
    while True:
        value = input("Enter application ID: ").strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Application ID must be a positive number.")


def add_flow():
    company = input("Company name: ").strip()
    role = input("Job role: ").strip()
    location = input("Location (optional): ").strip() or "Not specified"
    applied_date = input("Application date (YYYY-MM-DD, optional): ").strip() or "Not specified"
    if not company or not role:
        print("Company name and job role are required.")
        return
    status = choose_status()
    notes = input("Notes (optional): ").strip()
    add_application(company, role, location, applied_date, status, notes)


def display_rows(rows):
    if not rows:
        print("\nNo applications found.")
        return
    print()
    print("-" * 105)
    print(f"{'ID':<5} {'COMPANY':<22} {'ROLE':<24} {'LOCATION':<16} {'STATUS':<12} {'DATE':<14}")
    print("-" * 105)
    for row in rows:
        app_id, company, role, location, applied_date, status, _notes, _created = row
        print(f"{app_id:<5} {company[:21]:<22} {role[:23]:<24} "
              f"{location[:15]:<16} {status:<12} {applied_date[:13]:<14}")
    print("-" * 105)


def main():
    create_table()
    print("Welcome! Your applications are saved locally in jobs.db.")

    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()

        try:
            if choice == "1":
                add_flow()
            elif choice == "2":
                display_rows(view_applications())
            elif choice == "3":
                keyword = input("Enter company name or part of it: ").strip()
                display_rows(search_applications(keyword))
            elif choice == "4":
                app_id = read_application_id()
                status = choose_status()
                update_application_status(app_id, status)
            elif choice == "5":
                app_id = read_application_id()
                confirm = input(f"Delete application #{app_id}? (y/n): ").strip().lower()
                if confirm == "y":
                    delete_application(app_id)
                else:
                    print("Delete cancelled.")
            elif choice == "6":
                stats = get_application_stats()
                print("\nAPPLICATION SUMMARY")
                print("-" * 28)
                print(f"Total applications : {stats['total']}")
                for status in STATUSES:
                    print(f"{status:<18}: {stats.get(status, 0)}")
            elif choice == "7":
                print("Thank you for using Job Application Tracker. Goodbye!")
                break
            else:
                print("Invalid choice. Please select 1-7.")
        except (ValueError, RuntimeError) as error:
            print(f"Could not complete that action: {error}")


if __name__ == "__main__":
    main()
