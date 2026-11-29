# Week 5

## AI Chatbot 

A web-based chatbot application built with Python, Flask, PostgreSQL, Ollama and Gemma4.

## Overview

This project implements a locally hosted AI chatbot that stores conversations in a PostgreSQL database and provides a web interface for interacting with a large language model(Gemma4) running on Ollama.

### Features

- AI-powered chatbot using Ollama
- PostgreSQL conversation storage
- Conversation history retrieval
- Flask REST API
- Nginx reverse proxy
- Responsive user interface
- Persistent chat history after page reload
- Session ID cookie

---

## Architecture

```mermaid
flowchart LR

    User[User Browser]

    Nginx[Nginx Reverse Proxy]

    Flask[Flask Application]

    Ollama[Ollama LLM]

    DB[(PostgreSQL)]

    User --> Nginx
    Nginx --> Flask

    Flask --> Ollama
    Flask --> DB

    Ollama --> Flask
    DB --> Flask

    Flask --> User
```

---

## Chat Message Flow

```mermaid
sequenceDiagram

    participant User
    participant Browser
    participant Flask
    participant Ollama
    participant PostgreSQL

    User->>Browser: Send message
    Browser->>Flask: POST /viikko5/chat

    Flask->>PostgreSQL: Store user message

    Flask->>Ollama: Generate response

    Ollama-->>Flask: AI response

    Flask->>PostgreSQL: Store AI response

    Flask-->>Browser: Return JSON response

    Browser-->>User: Display AI answer
```

---

## History Retrieval

```mermaid
sequenceDiagram

    participant Browser
    participant Flask
    participant PostgreSQL

    Browser->>Flask: GET /viikko5/history

    Flask->>PostgreSQL: Query latest messages

    PostgreSQL-->>Flask: Message list

    Flask-->>Browser: JSON history

    Browser-->>Browser: Render messages
```

---

## Database Structure

### ChatMessage

| Column | Type |
|----------|----------|
| id | Integer |
| role | String(20) |
| content | Text |
| timestamp | DateTime |

---

## API Endpoints

### Send Message

```http
POST /viikko5/chat
```

Request:

```json
{
  "message": "Hello"
}
```

Response:

```json
{
  "response": "Hi, how can I help?"
}
```

---

### Load History

```http
GET /viikko5/history
```

Response:

```json
[
  {
    "role": "user",
    "content": "Hello"
  },
  {
    "role": "assistant",
    "content": "Hi!"
  }
]
```

---

## Technologies

- Python
- Flask
- PostgreSQL
- Ollama
- Gemma
- Nginx
- HTML
- CSS
- JavaScript

---

## Lessons Learned

During this project the following concepts were practiced:

- REST API development with Flask
- PostgreSQL database integration
- Reverse proxy configuration with Nginx
- Linux service deployment
- AI model hosting with Ollama
- Frontend and backend integration
- Persistent conversation history

