"""Command-line interface for the Campus Event Registration application."""

from .models import Event
from .service import EventService


def run() -> None:
    """Run the interactive menu until the user chooses Exit."""
    service = EventService()
    while True:
        print("\n=== Campus Event Registration ===")
        print("1. List events\n2. Register\n3. Cancel registration\n4. Add event (admin)\n5. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                events = service.list_events()
                if not events:
                    print("No events are available.")
                for event in events:
                    print(f"ID: {event.event_id} | {event.title} | "
                          f"{len(event.registrations)}/{event.capacity} registered")
            elif choice == "2":
                event_id = int(input("Event ID: ").strip())
                name = input("Student name: ")
                service.register_student(event_id, name)
                print("Registration successful.")
            elif choice == "3":
                event_id = int(input("Event ID: ").strip())
                name = input("Student name: ")
                service.cancel_registration(event_id, name)
                print("Registration cancelled.")
            elif choice == "4":
                event_id = int(input("New event ID: ").strip())
                title = input("Event title: ")
                capacity = int(input("Capacity: ").strip())
                service.add_event(Event(event_id, title, capacity))
                print("Event added successfully.")
            elif choice == "5":
                print("Goodbye.")
                break
            else:
                print("Invalid menu option. Choose 1-5.")
        except ValueError as exc:
            print(f"Input error: {exc}")
        except KeyError as exc:
            print(f"Not found: {exc}")


if __name__ == "__main__":
    run()
