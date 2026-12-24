"""Command-line interface for the Campus Event Registration application."""

from .models import Event
from .service import EventService


def _read_int(prompt: str, label: str) -> int:
    """Prompt for a whole number.

    Args:
        prompt: Text shown to the user.
        label: Field name used in the error message.

    Returns:
        The number entered.

    Raises:
        ValueError: If the input is not a whole number.
    """
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError(f"{label} must be a whole number.") from None


def run() -> None:
    """Run the interactive menu until the user chooses Exit or closes input."""
    service = EventService()
    while True:
        print("\n=== Campus Event Registration ===")
        print("1. List events\n2. Register\n3. Cancel registration\n4. Add event (admin)\n5. Exit")
        try:
            choice = input("Choose an option: ").strip()
            if choice == "1":
                events = service.list_events()
                if not events:
                    print("No events are available.")
                for event in events:
                    print(f"ID: {event.event_id} | {event.title} | "
                          f"{len(event.registrations)}/{event.capacity} registered")
            elif choice == "2":
                event_id = _read_int("Event ID: ", "Event ID")
                name = input("Student name: ")
                service.register_student(event_id, name)
                print("Registration successful.")
            elif choice == "3":
                event_id = _read_int("Event ID: ", "Event ID")
                name = input("Student name: ")
                service.cancel_registration(event_id, name)
                print("Registration cancelled.")
            elif choice == "4":
                event_id = _read_int("New event ID: ", "Event ID")
                title = input("Event title: ")
                capacity = _read_int("Capacity: ", "Capacity")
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
            print(f"Not found: {exc.args[0]}")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break


if __name__ == "__main__":
    run()
