from context_manager import build_context

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    },
    {
        "role": "user",
        "content": "Explain machine learning."
    },
    {
        "role": "assistant",
        "content": "Machine learning learns patterns from data."
    },
    {
        "role": "user",
        "content": "What is deep learning?"
    }
]

rag = """
Machine learning is a branch of AI.
Deep learning uses neural networks.
"""

result = build_context(messages, rag, 4000)

print(result)