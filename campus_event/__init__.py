"""Campus Event Registration application package."""

from .models import Event
from .service import EventService

__all__ = ["Event", "EventService"]
