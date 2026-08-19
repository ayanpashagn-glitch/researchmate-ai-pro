# ResearchMate AI — Pro Red/Black Dashboard

A Streamlit dashboard for the Research Agent.

## Features

- Modern chat dashboard
- Friendly responses to greetings and casual questions
- Continuous conversation
- Conversation memory
- Wikipedia tool
- Arxiv tool
- TakeUForward DSA retriever
- New conversation button
- Local Ollama model

## Run

### 1. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Install Ollama models

```bash
ollama pull llama3.1
ollama pull mxbai-embed-large
```

Make sure Ollama is running.

### 4. Start the dashboard

```bash
streamlit run app.py
```

Streamlit will show a local URL, normally:

```text
http://localhost:8501
```

Open it in your browser.

## Example conversation

You:
> Hi

ResearchMate:
> Hey! 👋 How can I help you today?

You:
> What is binary search?

ResearchMate:
> ...

You:
> Explain it more simply.

ResearchMate:
> ...

You:
> Give me Java code.

ResearchMate:
> ...

## Project structure

```text
research-agent-dashboard/
├── app.py
├── agent.py
├── requirements.txt
└── README.md
```


## UI

The dashboard uses a premium black/red robotic AI aesthetic with:
- dark command-center layout
- red AI status glow
- telemetry-style sidebar
- JetBrains Mono technical labels
- responsive chat interface
- research/coding/paper/chat capability cards
