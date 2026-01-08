# InsightFlow

Multi-modal time-series data insight middleware powered by LLM.

InsightFlow collects multi-modal data streams and discovers patterns and insights across the time dimension using AI.

## Features

- **Multi-modal Data Collection**: Support for camera analysis, chat messages, sensor readings, and custom events
- **Time-series Storage**: Efficient DuckDB-based storage with time-window aggregation
- **Pattern Detection**: Automatic pattern recognition across time windows
- **LLM-powered Insights**: Generate human-readable insights using Azure OpenAI or local LLM
- **Flexible Architecture**: Pluggable LLM providers and storage backends

## Installation

```bash
# Basic installation
pip install insightflow

# With Azure OpenAI support
pip install insightflow[azure]

# Development installation
pip install insightflow[dev]
```

## Quick Start

### Using Azure OpenAI

```python
import asyncio
from insightflow import InsightFlowClient, InsightFlowConfig, LLMProvider
from insightflow.llm.azure import AzureConfig

config = InsightFlowConfig(
    llm_provider=LLMProvider.AZURE,
    azure_config=AzureConfig(
        endpoint="https://your-endpoint.openai.azure.com",
        api_key="your-api-key",
        deployment="gpt-4o"
    )
)

async def main():
    client = InsightFlowClient(config)
    await client.start()

    # Log observations
    await client.log_observation(
        "User is working at desk, focused on coding",
        source="camera"
    )

    # Generate insights
    insight = await client.get_insight(
        time_window="1h",
        topic="productivity analysis"
    )
    print(insight.summary)

    await client.stop()

asyncio.run(main())
```

### Using Local LLM (llama.cpp)

```python
import asyncio
from insightflow import InsightFlowClient, InsightFlowConfig, LLMProvider
from insightflow.llm.local import LocalLLMConfig

config = InsightFlowConfig(
    llm_provider=LLMProvider.LOCAL,
    local_config=LocalLLMConfig(
        base_url="http://localhost:8082",  # llama-server endpoint
        model_name="gemma-3-12b"
    )
)

async def main():
    client = InsightFlowClient(config)
    await client.start()

    # Same API as Azure
    await client.log_observation("User is taking a break", source="camera")

    insight = await client.get_insight(time_window="30m")
    print(insight.summary)

    await client.stop()

asyncio.run(main())
```

## Core Concepts

### Events

Events are the basic unit of data in InsightFlow:

```python
from insightflow import Event, EventType

event = Event(
    event_type=EventType.CAMERA_ANALYSIS,
    source="front_camera",
    content="User is stretching",
    tags=["activity", "health"]
)
```

**Event Types:**
- `CAMERA_ANALYSIS`: Visual observations from camera
- `CHAT_MESSAGE`: User interactions and conversations
- `SENSOR_READING`: Numeric sensor data
- `ACTIVITY_LOG`: Activity tracking
- `CUSTOM`: Custom event types

### Insights

Insights are AI-generated summaries of patterns found in your data:

```python
from insightflow import Insight

# Insight structure
insight.summary       # Human-readable summary
insight.patterns      # Detected patterns
insight.recommendations  # Actionable recommendations
insight.confidence    # Confidence score (0-1)
```

### Sessions

Group related events into sessions:

```python
session_id = await client.start_session("morning_routine")
await client.log_observation("User woke up", source="camera")
await client.log_observation("User is exercising", source="camera")
await client.end_session(session_id)
```

## API Reference

### InsightFlowClient

| Method | Description |
|--------|-------------|
| `start()` | Initialize the client |
| `stop()` | Cleanup resources |
| `log_observation(content, source)` | Log a text observation |
| `log_chat(message, role)` | Log a chat message |
| `log_sensor(name, value, unit)` | Log a sensor reading |
| `get_insight(time_window, topic)` | Generate insight for time window |
| `start_session(name)` | Start a new session |
| `end_session(session_id)` | End a session |

### Time Windows

Supported time window formats:
- `"30m"` - 30 minutes
- `"1h"` - 1 hour
- `"4h"` - 4 hours
- `"1d"` - 1 day

## Configuration

### Environment Variables

```bash
# Azure OpenAI
export AZURE_OPENAI_ENDPOINT="https://your-endpoint.openai.azure.com"
export AZURE_OPENAI_API_KEY="your-api-key"
export AZURE_OPENAI_DEPLOYMENT="gpt-4o"

# Local LLM
export LOCAL_LLM_URL="http://localhost:8082"
```

### Configuration File

```python
from insightflow import InsightFlowConfig

config = InsightFlowConfig(
    db_path="./insights.db",           # DuckDB storage path
    llm_provider=LLMProvider.AZURE,    # LLM provider
    azure_config=AzureConfig(...),     # Azure configuration
    local_config=LocalLLMConfig(...),  # Local LLM configuration
)
```

## Development

```bash
# Clone the repository
git clone https://github.com/yourusername/insightflow.git
cd insightflow

# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run linter
ruff check src/
```

## License

Apache License 2.0 - see [LICENSE](LICENSE) for details.

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.
