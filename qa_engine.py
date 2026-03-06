from openai import OpenAI
OPENAI_API_KEY = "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"

def answer_question(context, question):
    client = OpenAI(api_key=OPENAI_API_KEY)

    prompt = f"""
Answer the question strictly using the context below.

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
