"""
Local LLM usage example for InsightFlow.

This example demonstrates how to use InsightFlow with a local LLM
running via llama.cpp server.

Prerequisites:
1. Download a model (e.g., Gemma 3 12B):
   huggingface-cli download google/gemma-3-12b-it-qat-q4_0-gguf gemma-3-12b-it-q4_0.gguf --local-dir .

2. Start llama-server:
   llama-server -m gemma-3-12b-it-q4_0.gguf --port 8082 -ngl 99 --host 0.0.0.0 -c 8192
"""

import asyncio
from insightflow import InsightFlowClient, InsightFlowConfig, LLMProvider
from insightflow.llm.local import LocalLLMConfig


async def main():
    # Configure with local LLM
    config = InsightFlowConfig(
        llm_provider=LLMProvider.LOCAL,
        local_config=LocalLLMConfig(
            base_url="http://localhost:8082",
            model_name="gemma-3-12b",
        ),
        db_path="./local_insights.db",
    )

    # Create and start client
    client = InsightFlowClient(config)
    await client.start()

    print("InsightFlow client started with local LLM!")

    # Start a session for grouped observations
    session_id = await client.start_session("morning_routine")
    print(f"\nStarted session: {session_id}")

    # Log observations within the session
    observations = [
        "User woke up and got out of bed",
        "User is doing morning stretches",
        "User is preparing breakfast",
        "User is eating breakfast while reading news",
        "User finished breakfast and cleaned up",
    ]

    for obs in observations:
        await client.log_observation(obs, source="camera")
        print(f"  Logged: {obs}")

    # End the session
    await client.end_session(session_id)
    print(f"\nSession {session_id} ended")

    # Generate insight for the session
    print("\nGenerating insight for morning routine...")

    insight = await client.get_insight(
        time_window="30m",
        topic="morning routine analysis"
    )

    print("\n" + "=" * 50)
    print("MORNING ROUTINE INSIGHT")
    print("=" * 50)
    print(f"\n{insight.summary}")

    # Cleanup
    await client.stop()
    print("\nClient stopped.")


if __name__ == "__main__":
    asyncio.run(main())
