# "I acknowledge the use of Microsoft
# ChatGPT (OpenAI) to review my code 
import core
def show_sessions(data):
    if not data:
        print("No sessions found.")
        return
    print("-" * 75)
    print(f"{'ID':<5} {'Subject':<15} {'Topic':<20} {'Hours':<10} {'Status':<12}")
    print("-" * 75)
    for s in data:
        print(f"{s['id']:<5} {s['subject']:<15} {s['topic']:<20} {s['hours']:<10} {s['status']:<12}")
    print("-" * 75)
def main():
    while True:
        print("\n===== STUDY PLANNER =====")
        print("1. Add Session")
        print("2. View Sessions")
        print("3. Search Session")
        print("4. Sort Sessions")
        print("5. Edit Session")
        print("6. Delete Session")
        print("7. Study Summary")
        print("8. Save Data")
        print("9. Reload Data")
        print("0. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            subject = input("Subject: ")
            topic = input("Topic: ")
            hours = input("Hours: ")
            status = input("Status (Pending/Completed): ").capitalize()
            print(core.add_session(subject, topic, hours, status))
        elif choice == "2":
            show_sessions(core.get_sessions())
        elif choice == "3":
            keyword = input("Search subject or topic: ")
            show_sessions(core.search_sessions(keyword))
        elif choice == "4":
            option = input("Sort by subject, hours or status: ")
            show_sessions(core.sort_sessions(option.lower()))
        elif choice == "5":
            try:
                sid = int(input("Session ID: "))
                subject = input("New subject: ")
                topic = input("New topic: ")
                hours = input("New hours: ")
                status = input("New status (Pending/Completed): ").capitalize()
                print(core.edit_session(sid, subject, topic, hours, status))
            except ValueError:
                print("Invalid ID.")
        elif choice == "6":
            try:
                sid = int(input("Session ID: "))
                print(core.delete_session(sid))
            except ValueError:
                print("Invalid ID.")
        elif choice == "7":
            print("\n===== STUDY SUMMARY =====")
            print("Total Hours:", core.total_hours())
            print("Completed Hours:", core.completed_hours())
            print("Remaining Hours:", core.remaining_hours())
            print("\n===== SUBJECT SUMMARY =====")
            for subject, hours in core.subject_summary().items():
                print(subject, ":", hours, "hours")
        elif choice == "8":
            print(core.save_data())
        elif choice == "9":
            core.load_data()
            print("Data reloaded.")
        elif choice == "0":
            core.save_data()
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()
