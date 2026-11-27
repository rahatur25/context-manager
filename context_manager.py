import tiktoken
import re

# Tokenizer
encoding = tiktoken.get_encoding("cl100k_base")


def count_tokens(text):
    return len(encoding.encode(text))


# Clip text at sentence boundaries
def clip_sentences(text, budget):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    result = []

    for sentence in sentences:
        candidate = " ".join(result + [sentence])

        if count_tokens(candidate) > budget:
            break

        result.append(sentence)

    return " ".join(result)


# Summarise overflow
def summarize_overflow(text, budget):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    if len(sentences) <= 2:
        return clip_sentences(text, budget)

    summary = sentences[0] + " " + sentences[-1]

    return clip_sentences(summary, budget)


def build_context(messages, rag, window):

    reply_room = 500

    system = next(
        (m["content"] for m in messages if m["role"] == "system"),
        "You are a helpful assistant."
    )

    latest_user = next(
        (m["content"] for m in reversed(messages)
         if m["role"] == "user"),
        ""
    )

    history = [
        m for m in messages
        if m["role"] not in ("system", "user")
    ]

    history_text = "\n".join(
        m["content"] for m in history
    )

    before_tokens = (
        count_tokens(system)
        + count_tokens(rag)
        + count_tokens(history_text)
        + count_tokens(latest_user)
    )

    # Component budgets
    system_budget = 500
    rag_budget = 1000
    history_budget = 1500
    user_budget = 500

    system = clip_sentences(system, system_budget)
    latest_user = clip_sentences(latest_user, user_budget)

    rag = summarize_overflow(rag, rag_budget)

    history_text = summarize_overflow(
        history_text, history_budget
    )

    # Keep space for system, user and model reply
    available = max(
        0,
        window - reply_room
        - count_tokens(system)
        - count_tokens(latest_user)
    )

    rag = clip_sentences(
        rag, min(rag_budget, available // 2)
    )

    history_text = clip_sentences(
        history_text,
        min(history_budget, available - count_tokens(rag))
    )

    final_messages = [
        {"role": "system", "content": system},
        {"role": "system", "content": "Reference context:\n" + rag},
        {"role": "assistant", "content": history_text},
        {"role": "user", "content": latest_user}
    ]

    after_tokens = sum(
        count_tokens(m["content"])
        for m in final_messages
    )

    print("Before tokens:", before_tokens)
    print("After tokens:", after_tokens)

    return final_messages


if __name__ == "__main__":

    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is AI security?"}
    ]

    rag = "AI security protects AI systems from attacks."

    result = build_context(messages, rag, 4000)

    print("\nFinal Context:")
    for message in result:
        print(message)