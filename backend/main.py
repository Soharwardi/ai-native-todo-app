from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.config import settings
from app.database.database import create_db_and_tables
from app.api.auth import router as auth_router
from app.api.tasks import router as tasks_router
from app.api.chatbot.chat import router as chat_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title=settings.app_name,
        debug=settings.debug,
        version="1.0.0",
        openapi_url=f"{settings.api_prefix}/openapi.json"
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, replace with specific origins
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        # Expose the authorization header for client-side access
        expose_headers=["Access-Control-Allow-Origin"]
    )

    # Include API routers
    app.include_router(
        auth_router,
        prefix=f"{settings.api_prefix}/auth",
        tags=["authentication"]
    )
    
    from app.api.dependencies import CurrentUserDep  # Import here to avoid circular imports
    app.include_router(
        tasks_router,
        prefix=f"{settings.api_prefix}/tasks",
        tags=["tasks"]
        # Authentication is handled at the individual endpoint level
    )
    
    app.include_router(
        chat_router,
        prefix=f"{settings.api_prefix}/chat",
        tags=["chatbot"]
        # Authentication is handled at the individual endpoint level
    )
    
    # Register event handlers for the consumer
    from app.events.consumer import event_consumer
    from app.events.handlers.task_handler import process_task_event_handler
    from app.events.handlers.reminder_handler import process_reminder_event_handler
    from app.events.handlers.audit_handler import process_audit_log_event_handler
    
    event_consumer.register_handler('task-events', process_task_event_handler)
    event_consumer.register_handler('reminder-events', process_reminder_event_handler)
    event_consumer.register_handler('audit-log', process_audit_log_event_handler)

    @app.on_event("startup")
    def on_startup():
        """Create database tables on startup."""
        create_db_and_tables()

    @app.get("/")
    def read_root():
        """Root endpoint for health check."""
        return {"message": "Todo API is running!"}

    @app.get(f"{settings.api_prefix}/health")
    def health_check():
        """Health check endpoint."""
        return {"status": "healthy", "api": settings.app_name}

    return app


# Create the main application instance
app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # Enable auto-reload during development
    )