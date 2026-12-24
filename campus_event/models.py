"""Data models for campus event registration."""

from dataclasses import dataclass, field


@dataclass
class Event:
    """Represent a campus event and its registrations.

    Attributes:
        event_id: Unique positive integer identifier.
        title: Non-empty event title.
        capacity: Maximum number of registrations (must be positive).
        registrations: Student names currently registered for this event.
    """

    event_id: int
    title: str
    capacity: int
    registrations: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Validate the fields; raise ValueError if any of them is invalid."""
        if not isinstance(self.event_id, int) or isinstance(self.event_id, bool) or self.event_id <= 0:
            raise ValueError("Event ID must be a positive integer.")
        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError("Event title cannot be empty.")
        if not self.title.isprintable() or len(self.title) > 100:
            raise ValueError("Event title must be printable and at most 100 characters.")
        if not isinstance(self.capacity, int) or isinstance(self.capacity, bool) or self.capacity <= 0:
            raise ValueError("Capacity must be a positive integer.")
