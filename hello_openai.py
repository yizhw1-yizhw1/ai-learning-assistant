"""Send one prompt to the OpenAI API and print the reply."""

from openai import OpenAI

client = OpenAI(timeout=30)  # reads OPENAI_API_KEY from the environment

response = client.responses.create(
    model="gpt-6-luna",
    input="In one sentence, what is adaptive learning?",
)

print(response.output_text)
print(f"Tokens used: {response.usage.total_tokens}")
