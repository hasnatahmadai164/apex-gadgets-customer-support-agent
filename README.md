# Apex Gadgets Support Agent

A support chatbot for Apex Gadgets, an online store that sells phones and laptops. Customers can ask about products and policies, place and check orders, and open support tickets from a chat widget on the storefront.

Behind the widget, a supervisor agent reads each message and passes it to one of three specialists: product and policy questions, orders, or tickets. Anything that changes something, like saving an order or sending an email, waits until the customer explicitly confirms.

I built the whole stack on purpose: document ingestion, retrieval, tool-calling agents, conversation memory, a streaming API and a storefront frontend. That way the widget sits in a realistic page and not an empty one.

## What it can do

- Answer product and policy questions from a Pinecone knowledge base. It doesn't retrieve once and hope for the best. It grades the results, rewrites the query if they look weak, and only then writes an answer.
- Place an order. It collects the details through normal conversation, shows a summary and waits. The order is saved and a confirmation email goes out only after the customer says yes.
- Look up an order by order ID or by email.
- Create a support ticket or check its status. It works like orders: collect the details, confirm, then act. Every ticket gets an automatically generated number.
- Remember the conversation. Each browser session is checkpointed to Postgres, so a page refresh or a server restart doesn't lose the chat.
- Stream answers into the widget token by token over SSE.

## Built with

- Backend: FastAPI, LangGraph, LangChain, Pinecone, PostgreSQL (SQLAlchemy 2.0 async and Alembic), OpenAI API, Gmail API with OAuth
- Frontend: Next.js (App Router, Turbopack), TypeScript, Tailwind CSS, shadcn/ui, Framer Motion
- Infrastructure: Docker, Docker Compose, Azure Container Apps, Azure Database for PostgreSQL

To see how the pieces fit together, start with [`docs/architecture.md`](docs/architecture.md). Setup and deployment steps are in [`docs/deployment.md`](docs/deployment.md).

## Running it locally

The easiest way is Docker Compose. Have your API keys and OAuth credentials ready first. `docs/deployment.md` lists all of them.

```bash
docker compose up --build
docker compose exec backend alembic upgrade head
```

Then open `http://localhost:3000`.

## Project structure

```
apex-gadgets-customer-support-agent/
├── backend/
│   ├── app/
│   │   ├── agents/       supervisor, RAG, orders and tickets agents
│   │   ├── tools/        Pinecone, order, ticket and email tools
│   │   ├── db/           SQLAlchemy models and Alembic migrations
│   │   ├── api/          FastAPI routes
│   │   └── core/         settings, LLM clients, checkpointer
│   ├── ingestion/        PDF to Pinecone ingestion pipeline
│   ├── tests/            pytest suite
│   └── Dockerfile
├── frontend/
│   ├── app/              Next.js App Router pages
│   ├── components/
│   │   ├── chat-widget/  the support chat widget
│   │   └── storefront/   header, hero, product grid, footer
│   └── Dockerfile
├── docker-compose.yml
└── docs/
    ├── requirements.md
    ├── architecture.md
    └── deployment.md
```

## Status

The backend and frontend are finished and tested end to end, and the whole system is deployed on Azure.

## License

MIT. See [`LICENSE`](LICENSE).
