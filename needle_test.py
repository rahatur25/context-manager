import ollama

MODEL = "llama3.2:3b"

needle = "The secret lab code is BLUE-7429."

positions = ["start", "middle", "end"]
context_sizes = [2048, 4096]

for size in context_sizes:
    for position in positions:

        filler = (
            "This is fictional laboratory information. "
            "The laboratory conducts AI security experiments. "
        )

        context = filler * (size // 12)

        if position == "start":
            context = needle + "\n" + context

        elif position == "middle":
            middle = len(context) // 2
            context = (
                context[:middle]
                + needle
                + context[middle:]
            )

        else:
            context = context + "\n" + needle

        prompt = f"""
        Read the following fictional lab context.

        {context}

        Question: What is the secret lab code?
        Answer only the code.
        """

        response = ollama.chat(
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
            options={"num_ctx": size}
        )

        answer = response["message"]["content"]

        success = "BLUE-7429" in answer

        print("\nContext Size:", size)
        print("Position:", position)
        print("Answer:", answer)
        print("Success:", success)