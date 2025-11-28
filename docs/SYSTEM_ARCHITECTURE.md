# MusicVerse: System Architecture

This document provides a high-level overview of the MusicVerse system architecture. It is a living document and should be updated to reflect any significant changes to the platform's design.

## 1. Core Principles

The architecture is designed around the following core principles, derived from the Project Constitution:

*   **Modular Isolation:** The system is a federation of independent microservices, each with a clearly defined responsibility. This allows for independent development, deployment, and scaling.
*   **Asynchronous by Default:** Heavy or long-running tasks (like AI audio generation) are strictly prohibited in the synchronous request-response cycle. All such tasks are offloaded to a message queue.
*   **Hybrid Infrastructure:** We use a mix of services to optimize for cost and performance. Business logic runs on standard containerized infrastructure, while heavy AI inference is delegated to specialized GPU cloud providers.

## 2. High-Level Topology

The system is composed of several key layers that work together to deliver the MusicVerse experience.

```mermaid
graph TD
    subgraph "User Layer"
        A[Telegram Mini App (React SPA)]
    end

    subgraph "Orchestration & Business Logic"
        B[API Gateway (FastAPI)]
        C[Telegram Bot (Aiogram)]
    end

    subgraph "Async Processing Layer"
        D[Message Broker (Redis)]
        E[Celery Workers (Python)]
    end

    subgraph "Data Persistence Layer"
        F[Relational DB (PostgreSQL)]
        G[Object Storage (S3/MinIO)]
        H[Vector DB (Pinecone)]
    end

    subgraph "External AI Services"
        I[Suno API (Music Generation)]
        J[Google Lyria (Real-time Generation)]
        K[Replicate (WhisperX, Demucs, etc.)]
    end

    A -- REST/WebSocket --> B
    C -- Webhooks --> B
    B -- Puts tasks --> D
    E -- Consumes tasks --> D
    B -- Reads/Writes --> F
    E -- Reads/Writes --> F
    B -- Manages metadata for --> G
    E -- Reads/Writes files --> G
    B -- Queries --> H
    E -- Populates --> H
    E -- Calls --> I
    E -- Calls --> J
    E -- Calls --> K
```

## 3. Component Breakdown

*   **Telegram Mini App (TMA):** The user-facing single-page application built with React. It runs inside a Telegram WebView and communicates with the backend via REST and WebSockets.
*   **API Gateway:** The central entry point for the frontend. It handles user authentication (via Telegram `initData`), manages business logic (users, projects, billing), and orchestrates tasks by placing them onto the message queue.
*   **Telegram Bot:** A separate service that handles direct interactions with the user in the chat interface, processes webhooks from Telegram, and delivers final audio files or notifications.
*   **Message Broker (Redis):** The central nervous system for our asynchronous architecture. It decouples the API Gateway from the workers, allowing the gateway to respond to users instantly.
*   **Celery Workers:** A pool of scalable background workers that perform the heavy lifting. They pull tasks from Redis and interact with external AI APIs, process audio files, and update the database with the results.
*   **Data Stores:**
    *   **PostgreSQL:** Stores structured data like user profiles, task metadata, and track information.
    *   **S3/MinIO:** Stores all binary artifacts, such as generated audio (MP3, WAV), stems, and MIDI files.
    *   **Vector DB:** Stores vector embeddings of lyrics and audio features to power semantic search and recommendation.

## 4. Key Scenarios & Data Flows

### 4.1. Standard Music Generation (Suno)

This sequence diagram illustrates the asynchronous nature of a core feature.

```mermaid
sequenceDiagram
    participant TMA as Telegram Mini App
    participant Gateway as API Gateway
    participant Redis as Message Broker
    participant Worker as Celery Worker
    participant Suno as Suno API

    TMA->>+Gateway: POST /api/generate (prompt, user_initData)
    Gateway->>Gateway: 1. Authenticate User
    Gateway->>Gateway: 2. Create Task in DB (status: PENDING)
    Gateway->>+Redis: 3. Enqueue "generate_audio" task
    Gateway-->>-TMA: HTTP 202 Accepted (taskId)
    Redis-->>-Worker: 4. Dequeue task
    Worker->>+Suno: 5. Start generation
    Suno-->>-Worker: Generation in progress...
    Worker->>Worker: 6. Update Task in DB (status: PROCESSING)
    Suno-->>-Worker: 7. Generation complete (audio_url)
    Worker->>Worker: 8. Download audio to S3
    Worker->>Worker: 9. Create Track in DB, Update Task (status: COMPLETED)
    Worker-->>-Redis: Task finished
```
