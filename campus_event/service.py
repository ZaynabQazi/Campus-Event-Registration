"""Business logic for managing events and student registrations."""

import unicodedata

from .models import Event

MAX_NAME_LENGTH = 100


def _clean_name(student_name: str) -> str:
    """Return the name with whitespace and Unicode form (NFC) normalised.

    Args:
        student_name: Raw name as typed by the user.

    Returns:
        The normalised name, with words separated by single spaces.

    Raises:
        ValueError: If the name is not a string, is empty, is longer than
            MAX_NAME_LENGTH, or contains non-printable characters.
    """
    if not isinstance(student_name, str) or not student_name.strip():
        raise ValueError("Student name cannot be empty.")
    name = unicodedata.normalize("NFC", " ".join(student_name.split()))
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError(f"Student name cannot exceed {MAX_NAME_LENGTH} characters.")
    if not name.isprintable():
        raise ValueError("Student name contains invalid characters.")
    return name


class EventService:
    """Manage events in memory.

    This service is the single point for application rules. Data is held in
    memory and is reset when the application exits.
    """

    def __init__(self) -> None:
        self._events: dict[int, Event] = {}

    def add_event(self, event: Event) -> None:
        """Store a new event (side effect: changes the service's event list).

        Args:
            event: A validated Event.

        Raises:
            ValueError: If the event ID already exists.
        """
        if event.event_id in self._events:
            raise ValueError(f"Event ID {event.event_id} already exists.")
        self._events[event.event_id] = event

    def list_events(self) -> list[Event]:
        """Return all events ordered by event ID."""
        return [self._events[key] for key in sorted(self._events)]

    def get_event(self, event_id: int) -> Event:
        """Look up one event.

        Args:
            event_id: Integer ID of the event.

        Returns:
            The stored Event object (not a copy).

        Raises:
            ValueError: If event_id is not an integer.
            KeyError: If no event has that ID.
        """
        if not isinstance(event_id, int) or isinstance(event_id, bool):
            raise ValueError("Event ID must be an integer.")
        try:
            return self._events[event_id]
        except KeyError as exc:
            raise KeyError(f"Event ID {event_id} does not exist.") from exc

    def register_student(self, event_id: int, student_name: str) -> None:
        """Register a student after validating name, event, duplicates, capacity.

        Args:
            event_id: ID of an existing event.
            student_name: Name to register; whitespace is normalised.

        Raises:
            ValueError: For an invalid name, duplicate registration, or full event.
            KeyError: If the event ID does not exist.

        Side effects:
            Appends the normalised name to the event's registrations.
        """
        normalized_name = _clean_name(student_name)
        event = self.get_event(event_id)
        if any(name.casefold() == normalized_name.casefold() for name in event.registrations):
            raise ValueError("Student is already registered for this event.")
        if len(event.registrations) >= event.capacity:
            raise ValueError("Event is full; registration is closed.")
        event.registrations.append(normalized_name)

    def cancel_registration(self, event_id: int, student_name: str) -> None:
        """Cancel a registration, matching the name without regard to case.

        Args:
            event_id: ID of an existing event.
            student_name: Name to remove; whitespace is normalised.

        Raises:
            ValueError: If the name is invalid or not registered.
            KeyError: If the event ID does not exist.

        Side effects:
            Removes the name from the event's registrations.
        """
        normalized_name = _clean_name(student_name)
        event = self.get_event(event_id)
        for registered_name in event.registrations:
            if registered_name.casefold() == normalized_name.casefold():
                event.registrations.remove(registered_name)
                return
        raise ValueError("Student is not registered for this event.")
