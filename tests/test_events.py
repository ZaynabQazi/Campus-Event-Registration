"""Automated tests for event registration business rules."""

import pytest

from campus_event.models import Event
from campus_event.service import EventService


@pytest.fixture
def service() -> EventService:
    manager = EventService()
    manager.add_event(Event(1, "Python Workshop", 2))
    return manager


def test_event_creation_and_listing(service: EventService) -> None:
    assert len(service.list_events()) == 1
    assert service.list_events()[0].title == "Python Workshop"


def test_successful_registration(service: EventService) -> None:
    service.register_student(1, "Ayesha")
    assert service.get_event(1).registrations == ["Ayesha"]


def test_duplicate_registration_is_rejected(service: EventService) -> None:
    service.register_student(1, "Ayesha")
    with pytest.raises(ValueError, match="already registered"):
        service.register_student(1, " ayesha ")


def test_invalid_event_id_is_rejected(service: EventService) -> None:
    with pytest.raises(KeyError, match="does not exist"):
        service.register_student(99, "Ayesha")


def test_capacity_limit_is_enforced(service: EventService) -> None:
    service.register_student(1, "Ayesha")
    service.register_student(1, "Bilal")
    with pytest.raises(ValueError, match="full"):
        service.register_student(1, "Hira")


def test_cancellation(service: EventService) -> None:
    service.register_student(1, "Ayesha")
    service.cancel_registration(1, "Ayesha")
    assert service.get_event(1).registrations == []


def test_empty_student_name_is_rejected(service: EventService) -> None:
    with pytest.raises(ValueError, match="cannot be empty"):
        service.register_student(1, "   ")


def test_event_capacity_must_be_positive() -> None:
    with pytest.raises(ValueError, match="positive integer"):
        Event(2, "Invalid Capacity", 0)


def test_cancel_unregistered_student_is_rejected(service: EventService) -> None:
    with pytest.raises(ValueError, match="not registered"):
        service.cancel_registration(1, "Nobody")


def test_event_ids_must_be_unique(service: EventService) -> None:
    with pytest.raises(ValueError, match="already exists"):
        service.add_event(Event(1, "Duplicate ID", 10))


@pytest.mark.parametrize("variant", ["Ali  Khan", "ali\tkhan", "  ALI   KHAN "])
def test_spacing_variants_are_duplicates(service: EventService, variant: str) -> None:
    service.register_student(1, "Ali Khan")
    with pytest.raises(ValueError, match="already registered"):
        service.register_student(1, variant)


@pytest.mark.parametrize("name", ["A" * 101, "Ali\x1b[2J"])
def test_unsafe_student_name_is_rejected(service: EventService, name: str) -> None:
    with pytest.raises(ValueError, match="Student name"):
        service.register_student(1, name)


def test_name_of_exactly_100_characters_is_accepted(service: EventService) -> None:
    service.register_student(1, "A" * 100)
    assert len(service.get_event(1).registrations) == 1


def test_seat_is_reusable_after_cancellation(service: EventService) -> None:
    service.register_student(1, "Ayesha")
    service.register_student(1, "Bilal")
    service.cancel_registration(1, "Ayesha")
    service.register_student(1, "Hira")
    assert service.get_event(1).registrations == ["Bilal", "Hira"]


@pytest.mark.parametrize("event_id, title", [(0, "Talk"), (-1, "Talk"), (2, "   ")])
def test_invalid_event_data_is_rejected(event_id: int, title: str) -> None:
    with pytest.raises(ValueError):
        Event(event_id, title, 5)


def test_unicode_variants_are_duplicates(service: EventService) -> None:
    service.register_student(1, "Jos\u00e9")
    with pytest.raises(ValueError, match="already registered"):
        service.register_student(1, "Jose\u0301")


def test_non_integer_event_id_is_rejected(service: EventService) -> None:
    with pytest.raises(ValueError, match="must be an integer"):
        service.get_event("1")


def test_overlong_event_title_is_rejected() -> None:
    with pytest.raises(ValueError, match="at most 100"):
        Event(2, "A" * 101, 5)


def test_cancel_second_registration(service: EventService) -> None:
    service.register_student(1, "Ayesha")
    service.register_student(1, "Bilal")
    service.cancel_registration(1, "Bilal")
    assert service.get_event(1).registrations == ["Ayesha"]
