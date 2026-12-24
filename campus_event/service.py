"""Business logic for managing events and student registrations."""

from .models import Event


class EventService:
    """Manage events in memory.

    This service is the single point for application rules. Data is held in
    memory and is reset when the application exits.
    """

    def __init__(self) -> None:
        self._events: dict[int, Event] = {}

    def add_event(self, event: Event) -> None:
        """Add an event; raise ValueError if its ID already exists."""
        if event.event_id in self._events:
            raise ValueError(f"Event ID {event.event_id} already exists.")
        self._events[event.event_id] = event

    def list_events(self) -> list[Event]:
        """Return all events ordered by event ID."""
        return [self._events[key] for key in sorted(self._events)]

    def get_event(self, event_id: int) -> Event:
        """Return an event or raise KeyError when the ID is unknown."""
        if not isinstance(event_id, int) or isinstance(event_id, bool):
            raise ValueError("Event ID must be an integer.")
        try:
            return self._events[event_id]
        except KeyError as exc:
            raise KeyError(f"Event ID {event_id} does not exist.") from exc

    def register_student(self, event_id: int, student_name: str) -> None:
        """Register a student after validating name, event, duplicates, capacity.

        Raises:
            ValueError: For an empty name, duplicate registration, or full event.
            KeyError: If the event ID does not exist.
        """
        if not isinstance(student_name, str) or not student_name.strip():
            raise ValueError("Student name cannot be empty.")
        event = self.get_event(event_id)
        normalized_name = student_name.strip()
        if any(name.casefold() == normalized_name.casefold() for name in event.registrations):
            raise ValueError("Student is already registered for this event.")
        if len(event.registrations) >= event.capacity:
            raise ValueError("Event is full; registration is closed.")
        event.registrations.append(normalized_name)

    def cancel_registration(self, event_id: int, student_name: str) -> None:
        """Cancel a student's registration; raise ValueError if not registered."""
        if not isinstance(student_name, str) or not student_name.strip():
            raise ValueError("Student name cannot be empty.")
        event = self.get_event(event_id)
        normalized_name = student_name.strip()
        for registered_name in event.registrations:
            if registered_name.casefold() == normalized_name.casefold():
                event.registrations.remove(registered_name)
                return
        raise ValueError("Student is not registered for this event.")
