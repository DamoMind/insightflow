"""Tests for Event and Insight data classes."""

import pytest
from datetime import datetime

from insightflow.core.event import Event, EventType, Insight


class TestEvent:
    """Tests for Event dataclass."""

    def test_create_event(self):
        """Test creating an event with required fields."""
        event = Event(
            event_type=EventType.CAMERA_ANALYSIS,
            source="test_camera",
            content="User is sitting at desk"
        )

        assert event.id is not None
        assert len(event.id) > 0
        assert event.event_type == EventType.CAMERA_ANALYSIS
        assert event.source == "test_camera"
        assert event.content == "User is sitting at desk"

    def test_event_has_timestamp(self):
        """Test that events have timestamps."""
        event = Event(
            event_type=EventType.CHAT_MESSAGE,
            source="chat",
            content="Hello"
        )

        assert event.timestamp is not None
        assert isinstance(event.timestamp, datetime)

    def test_event_types(self):
        """Test all event types."""
        types = [
            EventType.CAMERA_ANALYSIS,
            EventType.CHAT_MESSAGE,
            EventType.SENSOR_READING,
            EventType.ACTIVITY_LOG,
            EventType.CUSTOM,
        ]

        for event_type in types:
            event = Event(
                event_type=event_type,
                source="test",
                content="Test content"
            )
            assert event.event_type == event_type

    def test_event_with_optional_fields(self):
        """Test creating event with optional fields."""
        event = Event(
            event_type=EventType.SENSOR_READING,
            source="temperature",
            content="Room temperature",
            numeric_value=23.5,
            tags=["indoor", "ambient"],
            session_id="session_123",
            data={"unit": "celsius"},
            metadata={"sensor_id": "temp_001"}
        )

        assert event.numeric_value == 23.5
        assert "indoor" in event.tags
        assert event.session_id == "session_123"
        assert event.data["unit"] == "celsius"
        assert event.metadata["sensor_id"] == "temp_001"


class TestInsight:
    """Tests for Insight dataclass."""

    def test_create_insight(self):
        """Test creating an insight."""
        insight = Insight(
            time_window="1h",
            summary="User was productive during the observed period.",
            patterns="Consistent focus with regular breaks.",
            recommendations="Continue current work pattern.",
            confidence=0.85,
            source_events_count=15
        )

        assert insight.id is not None
        assert insight.time_window == "1h"
        assert "productive" in insight.summary
        assert insight.confidence == 0.85
        assert insight.source_events_count == 15

    def test_insight_has_created_at(self):
        """Test that insights have creation timestamp."""
        insight = Insight(
            time_window="30m",
            summary="Test summary",
            source_events_count=5
        )

        assert insight.created_at is not None
        assert isinstance(insight.created_at, datetime)

    def test_insight_with_minimal_fields(self):
        """Test insight with only required fields."""
        insight = Insight(
            time_window="4h",
            summary="Summary only",
            source_events_count=10
        )

        assert insight.summary == "Summary only"
        assert insight.patterns is None
        assert insight.recommendations is None
        assert insight.confidence == 0.0
