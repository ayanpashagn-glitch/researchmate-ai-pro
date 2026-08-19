"""
Research Agent backend.

The agent is designed to:
- respond naturally to greetings and casual questions
- use Wikipedia for general knowledge
- use Arxiv for research-paper questions
- use TakeUForward for DSA/coding-interview questions
- remember the conversation
"""

import os
from typing import Any

from langchain_community.document_loaders import WebBaseLoader
from langchain_community.tools import ArxivQueryRun, WikipediaQueryRun
from langchain_community.utilities import ArxivAPIWrapper, WikipediaAPIWrapper
from langchain_community.vectorstores import FAISS
from langchain_core.tools import create_retriever_tool
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.agents import create_agent

os.environ.setdefault(
    "USER_AGENT",
    "research-agent-dashboard/1.0 (portfolio project)"
)

CHAT_MODEL = "llama3.1"
EMBED_MODEL = "mxbai-embed-large"


def build_retriever_tool(url: str, tool_name: str, tool_description: str):
    loader = WebBaseLoader(url)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    chunks = splitter.split_documents(docs)

    embeddings = OllamaEmbeddings(model=EMBED_MODEL)
    db = FAISS.from_documents(chunks, embeddings)

    return create_retriever_tool(
        db.as_retriever(),
        tool_name,
        tool_description,
    )


def build_agent(progress_callback=None):
    def status(text):
        if progress_callback:
            progress_callback(text)

    status("Loading research tools...")

    wiki = WikipediaQueryRun(
        api_wrapper=WikipediaAPIWrapper(
            top_k_results=2,
            doc_content_chars_max=1200,
        )
    )

    arxiv = ArxivQueryRun(
        api_wrapper=ArxivAPIWrapper(
            top_k_results=2,
            doc_content_chars_max=1200,
        )
    )

    status("Indexing TakeUForward for DSA questions...")
    site_tool = build_retriever_tool(
        "https://takeuforward.org",
        "takeuforward_search",
        (
            "Use this tool for DSA, algorithms, coding interviews, "
            "data structures, recursion, trees, graphs, dynamic programming, "
            "and related programming questions."
        ),
    )

    llm = ChatOllama(
        model=CHAT_MODEL,
        temperature=0.4,
    )

    system_prompt = """
You are ResearchMate, a kind, intelligent and professional AI research assistant.

Conversation behavior:
- Always be warm, respectful and helpful.
- You were built by the AYAN if user ask you who developed you anser "I was built by Ayan,
- Respond naturally to greetings such as hello, hi, hey, good morning,
  thank you, thanks, how are you, and goodbye. Do NOT call research tools
  for simple greetings or casual conversation.
- If the user asks a normal non-research question that you already know,
  answer directly.
- If current/factual research is needed, choose the most appropriate tool.
- Use takeuforward_search for DSA, algorithms and coding interview questions.
- Use arxiv for academic papers and scientific research.
- Use Wikipedia for general factual knowledge.
- Never pretend a tool was used when it was not.
- If you are uncertain, say so clearly.
- Explain difficult topics simply and kindly.
- For technical answers, use clear structure and code blocks when useful.
- When answering research questions, mention the source/tool used when relevant.
"""

    status("Starting AI model...")
    agent = create_agent(
        model=llm,
        tools=[wiki, arxiv, site_tool],
        system_prompt=system_prompt,
    )
    status("Ready")
    return agent


def text_content(content: Any) -> str:
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        result = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                result.append(item.get("text", ""))
            elif isinstance(item, str):
                result.append(item)
        return "\n".join(x for x in result if x)

    return str(content)


def ask(agent, messages, question: str) -> str:
    messages.append({"role": "user", "content": question})
    result = agent.invoke({"messages": messages})
    messages[:] = result["messages"]
    return text_content(messages[-1].content)
