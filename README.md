# 🤖 NOVA — AI IT Support Assistant

NOVA is an AI-powered IT support assistant designed to help users with common technical support requests and ticket-related queries.

The project combines Artificial Intelligence, Python, structured ticket data, and conversation memory to create a more efficient and consistent IT support experience.

## 🎯 Project Goal

The goal of NOVA is to automate part of the first-line IT support process by allowing users to interact with an AI assistant that can understand their requests, provide support, and retrieve relevant ticket information.

The project is being developed incrementally as a practical exploration of AI agents, automation, and IT service management.

## 🤖 What NOVA Can Do

* Understand natural-language IT support requests.
* Interact with users through a conversational interface.
* Collect and process user information.
* Search ticket information using a user's email.
* Retrieve open tickets associated with a user.
* Maintain conversation context and history.
* Use structured data to simulate IT service management information.
* Connect to an LLM through the OpenAI API.

## 🏗️ Project Structure

```text
NOVA-AI-IT-Support/
│
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── llm.py
│   ├── memoria.py
│   ├── prompts.py
│   └── tickets_data/
│       └── tickets.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 🛠️ Tech Stack

* Python
* OpenAI API
* python-dotenv
* JSON / structured data
* Git & GitHub

## 🔄 How It Works

A simplified version of the current workflow is:

```text
User
  ↓
NOVA
  ↓
LLM / AI Processing
  ↓
User Intent & Information
  ↓
Ticket Data / Conversation Memory
  ↓
Response
```

For ticket-related requests, NOVA can use the user's email to identify and retrieve relevant ticket information.

## 💬 Example

```text
NOVA: ¿Cuál es tu email?

Usuario: jose@sony.com

NOVA: ¿En qué puedo ayudarte?

Usuario: ¿Tengo algún ticket abierto?

NOVA:
Busca los tickets asociados al email
↓
Procesa la información
↓
Devuelve los tickets encontrados
```

## 🔐 Security

API credentials are not stored directly in the source code.

Environment variables are loaded through a `.env` file, which is excluded from version control through `.gitignore`.

Example:

```text
OPENAI_API_KEY=your_api_key_here
```

Never commit real API keys, passwords, credentials, or private user information to the repository.

## 🚧 Current Development

NOVA is an evolving project.

Current development focuses on:

* Improving AI agent behavior.
* Expanding ticket management capabilities.
* Improving conversation memory.
* Adding more support scenarios.
* Connecting the assistant with automation workflows.
* Exploring integrations with n8n and other business tools.

## 🚀 Future Improvements

Planned improvements include:

* Integration with real ticket management systems.
* More advanced AI agent workflows.
* Retrieval-Augmented Generation (RAG).
* Knowledge base integration.
* Automated ticket creation and classification.
* Additional API integrations.
* Better monitoring and error handling.
* Integration with collaboration platforms such as Microsoft Teams or Slack.

## 👨‍💻 About the Project

NOVA is a personal project created to combine my professional experience in IT support with my growing knowledge of Artificial Intelligence, automation, APIs, and AI agents.

The project reflects my interest in using technology to improve IT support processes and reduce repetitive manual tasks.
