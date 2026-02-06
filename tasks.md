5 GenAI Tasks: Easy → Difficult
Task 1: Text Summarizer (Easy) - 3-4 hours
Goal: Understand LLM API calls and prompt engineering
python# Build a simple summarizer
- Use OpenAI/Gemini API
- Input: Long text or PDF
- Output: Summary in bullet points

Key Learnings:
✓ API authentication & rate limits
✓ Prompt engineering basics
✓ Token counting and cost management
✓ Error handling (API failures)

Bonus: Add "summary length" control (short/medium/long)
Success Criteria: Summarize a 5-page document accurately

Task 2: Custom Chatbot with Memory (Medium) - 6-8 hours
Goal: Learn conversation state management
python# Build a chatbot that remembers context
- Use LangChain ConversationChain
- Store chat history (in-memory first)
- Handle multi-turn conversations

Key Learnings:
✓ Conversation memory types (Buffer, Summary, Token)
✓ Context window management
✓ System prompts vs user prompts
✓ Streaming responses

Bonus: Add a "clear history" feature and personality customization
Success Criteria: Chat maintains context over 5+ exchanges

Task 3: Document Q&A with RAG (Medium-Hard) - 10-12 hours
Goal: Build RAG from scratch (your strength area!)
python# Create a "Chat with PDF" application
Phase 1: Ingestion
- PDF text extraction
- Text chunking (experiment with sizes: 500/1000 tokens)
- Generate embeddings (Gemini/OpenAI)
- Store in ChromaDB/FAISS

Phase 2: Retrieval
- Semantic search with similarity threshold
- Retrieve top-k chunks
- Re-rank results (optional)

Phase 3: Generation
- Construct prompt with retrieved context
- Generate answer with source citations
- Handle "I don't know" gracefully

Key Learnings:
✓ Chunking strategies and their impact
✓ Embedding models comparison
✓ Vector search and similarity metrics
✓ Prompt construction with context
✓ Hallucination reduction techniques

Bonus: Add metadata filtering (by date, author, section)
Success Criteria: Accurately answer questions from a 50+ page document

Task 4: Multi-Agent System (Hard) - 15-20 hours
Goal: Understand agent orchestration (like your MedAI!)
python# Build a Research Assistant with 3 agents
Agent 1: Web Searcher
- Searches the web for information
- Extracts relevant data

Agent 2: Analyzer
- Processes search results
- Identifies key insights

Agent 3: Writer
- Compiles final report
- Formats output

Use LangGraph or CrewAI

Key Learnings:
✓ Agent definition and roles
✓ Tool creation and invocation
✓ Agent-to-agent communication
✓ State management across agents
✓ Error recovery and fallbacks

Bonus: Add a "Fact Checker" agent to verify claims
Success Criteria: Given a topic, produce a 2-page research report

Task 5: Production-Ready RAG API (Advanced) - 20-25 hours
Goal: Deploy a scalable GenAI system
python# Build an enterprise-grade RAG service
Backend:
- FastAPI with async endpoints
- PostgreSQL + pgvector for storage
- Redis for caching LLM responses
- Background jobs for document processing (Celery)

Features:
- User authentication (JWT)
- Document upload & processing queue
- Query history and analytics
- Rate limiting per user
- Cost tracking (token usage)
- A/B testing different prompts

Monitoring:
- Log all queries and responses
- Track retrieval accuracy
- Measure latency (p50, p95, p99)

Deployment:
- Docker containerization
- Environment config management
- Health check endpoints

Key Learnings:
✓ Production API design patterns
✓ Caching strategies for LLMs
✓ Database optimization for vectors
✓ Async processing patterns
✓ Security best practices
✓ Observability and debugging
✓ Cost optimization

Bonus: Deploy on Railway/Render with CI/CD
Success Criteria: Handle 100+ concurrent users, <2s response time

Recommended Learning Path
Week 1: Task 1 + 2 (Get comfortable with APIs)
Week 2: Task 3 (Deep dive into RAG - your strength!)
Week 3: Task 4 (Learn agent orchestration)
Week 4-5: Task 5 (Build production system)
Resources for Each Task
Task 1-2:

OpenAI/Gemini API docs
LangChain documentation (basics)

Task 3:

"Building RAG from Scratch" tutorials
Embedding models comparison guide

Task 4:

LangGraph tutorials
ReAct pattern paper

Task 5:

FastAPI best practices
Production LLM deployment guides


Start Here (Today!):
Pick Task 1 and build it in the next 3-4 hours. Here's your specific homework:

Sign up for OpenAI/Gemini API (get free credits)
Write a Python script that:

Takes text input
Sends to LLM with a summarization prompt
Prints the result
