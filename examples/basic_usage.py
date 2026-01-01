"""
Basic usage example for InsightFlow.

This example demonstrates how to use InsightFlow with Azure OpenAI
to collect observations and generate insights.
"""

import asyncio
import os
from insightflow import InsightFlowClient, InsightFlowConfig, LLMProvider
from insightflow.llm.azure import AzureConfig


async def main():
    # Configure with Azure OpenAI
    config = InsightFlowConfig(
        llm_provider=LLMProvider.AZURE,
        azure_config=AzureConfig(
            endpoint=os.environ.get("AZURE_OPENAI_ENDPOINT", "https://your-endpoint.openai.azure.com"),
            api_key=os.environ.get("AZURE_OPENAI_API_KEY", "your-api-key"),
            deployment=os.environ.get("AZURE_OPENAI_DEPLOYMENT", "gpt-4o"),
        ),
        db_path=":memory:",  # Use in-memory database for demo
    )

    # Create and start client
    client = InsightFlowClient(config)
    await client.start()

    print("InsightFlow client started!")

    # Log some observations
    print("\nLogging observations...")

    await client.log_observation(
        "User is sitting at desk, focused on computer screen",
        source="camera"
    )

    await client.log_observation(
        "User reached for water bottle, took a drink",
        source="camera"
    )

    await client.log_observation(
        "User stretched and looked away from screen briefly",
        source="camera"
    )

    # Log a sensor reading
    await client.log_sensor(
        name="room_temperature",
        value=23.5,
        unit="celsius"
    )

    # Log a chat message
    await client.log_chat(
        message="What's the weather like today?",
        role="user"
    )

    print("Observations logged successfully!")

    # Generate insight
    print("\nGenerating insight...")

    insight = await client.get_insight(
        time_window="1h",
        topic="productivity and health analysis"
    )

    print("\n" + "=" * 50)
    print("INSIGHT GENERATED")
    print("=" * 50)
    print(f"\nSummary:\n{insight.summary}")

    if insight.patterns:
        print(f"\nPatterns detected:\n{insight.patterns}")

    if insight.recommendations:
        print(f"\nRecommendations:\n{insight.recommendations}")

    print(f"\nConfidence: {insight.confidence:.2%}")
    print(f"Source events: {insight.source_events_count}")

    # Cleanup
    await client.stop()
    print("\nClient stopped.")


if __name__ == "__main__":
    asyncio.run(main())
