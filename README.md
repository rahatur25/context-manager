# context-manager
A Python-based Context Manager for AI applications that manages LLM context windows, token budgets, conversation history, and RAG content. Includes token counting, overflow handling, and Needle Testing to evaluate information retrieval across different context sizes and positions.
# Context Manager

## Project Overview
This project implements a basic Context Manager for AI applications.

## Features
- Token counting using tiktoken
- Context window management
- Token budget allocation
- Sentence-boundary clipping
- Basic overflow summarization
- Needle Test for context retrieval

## Requirements
- Python 3
- tiktoken
- ollama
- Ollama local model: llama3.2:3b

## Installation

```bash
pip install -r requirements.txt
```

## Run Context Manager

```bash
python3 test_context.py
```

## Run Needle Test

```bash
python3 needle_test.py
```

## Context Attack and Defense

Attack: Context Poisoning.

Defense: Validate retrieved information, use trusted sources, and separate system instructions from untrusted content.
