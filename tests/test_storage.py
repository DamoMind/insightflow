"""Tests for DuckDB storage."""

import pytest
from datetime import datetime, timedelta

from insightflow.core.event import Event, EventType
from insightflow.storage.duckdb import DuckDBStorage


class TestDuckDBStorage:
    """Tests for DuckDBStorage class."""

    @pytest.fixture
    def storage(self):
        """Create an in-memory storage instance."""
        db = DuckDBStorage(":memory:")
        db.initialize()
        yield db
        db.close()

    def test_initialize(self, storage):
        """Test storage initialization."""
        assert storage is not None

    def test_store_event(self, storage):
        """Test storing an event."""
        event = Event(
            event_type=EventType.CAMERA_ANALYSIS,
            source="test_camera",
            content="Test observation"
        )

        event_id = storage.store_event(event)

        assert event_id == event.id
        assert len(event_id) > 0

    def test_get_events(self, storage):
        """Test retrieving events."""
        # Store some events
        for i in range(5):
            event = Event(
                event_type=EventType.CAMERA_ANALYSIS,
                source="test_camera",
                content=f"Test observation {i}"
            )
            storage.store_event(event)

        # Retrieve events
        since = datetime.utcnow() - timedelta(hours=1)
        events = storage.get_events(since)

        assert len(events) == 5

    def test_get_events_by_type(self, storage):
        """Test filtering events by type."""
        # Store different event types
        storage.store_event(Event(
            event_type=EventType.CAMERA_ANALYSIS,
            source="camera",
            content="Camera event"
        ))
        storage.store_event(Event(
            event_type=EventType.CHAT_MESSAGE,
            source="chat",
            content="Chat event"
        ))

        # Retrieve only camera events
        since = datetime.utcnow() - timedelta(hours=1)
        events = storage.get_events(since, event_type=EventType.CAMERA_ANALYSIS)

        assert len(events) == 1
        assert events[0].event_type == EventType.CAMERA_ANALYSIS

    def test_get_events_by_source(self, storage):
        """Test filtering events by source."""
        storage.store_event(Event(
            event_type=EventType.CAMERA_ANALYSIS,
            source="camera_1",
            content="From camera 1"
        ))
        storage.store_event(Event(
            event_type=EventType.CAMERA_ANALYSIS,
            source="camera_2",
            content="From camera 2"
        ))

        since = datetime.utcnow() - timedelta(hours=1)
        events = storage.get_events(since, source="camera_1")

        assert len(events) == 1
        assert events[0].source == "camera_1"

    def test_get_event_count(self, storage):
        """Test getting event count."""
        for i in range(10):
            storage.store_event(Event(
                event_type=EventType.CAMERA_ANALYSIS,
                source="camera",
                content=f"Event {i}"
            ))

        since = datetime.utcnow() - timedelta(hours=1)
        count = storage.get_event_count(since)

        assert count == 10

    def test_event_with_numeric_value(self, storage):
        """Test storing events with numeric values."""
        event = Event(
            event_type=EventType.SENSOR_READING,
            source="temperature_sensor",
            content="Temperature reading",
            numeric_value=23.5
        )

        storage.store_event(event)

        since = datetime.utcnow() - timedelta(hours=1)
        events = storage.get_events(since)

        assert len(events) == 1
        assert events[0].numeric_value == 23.5

    def test_event_with_tags(self, storage):
        """Test storing events with tags."""
        event = Event(
            event_type=EventType.ACTIVITY_LOG,
            source="activity_tracker",
            content="User is exercising",
            tags=["health", "exercise", "morning"]
        )

        storage.store_event(event)

        since = datetime.utcnow() - timedelta(hours=1)
        events = storage.get_events(since)

        assert len(events) == 1
        assert "health" in events[0].tags
        assert "exercise" in events[0].tags
