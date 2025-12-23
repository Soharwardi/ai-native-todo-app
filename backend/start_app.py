"""Start script for the AI-Native Todo Application with event-driven architecture"""

import asyncio
import threading
import uvicorn
from main import create_app
from app.events.consumer import event_consumer


def start_consumer():
    """Start the Kafka event consumer in a separate thread"""
    event_consumer.start_consuming()


def start_api():
    """Start the FastAPI application"""
    app = create_app()
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    print("Starting AI-Native Todo Application with event-driven architecture...")
    
    # Start the event consumer in a separate thread
    consumer_thread = threading.Thread(target=start_consumer, daemon=True)
    consumer_thread.start()
    
    print("Event consumer started in background thread")
    print("Starting FastAPI application...")
    
    # Start the API server in the main thread
    start_api()