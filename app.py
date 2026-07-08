from openai import OpenAI
import os

print(os.getcwd())
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

while True:

    question = input("\nEnter an SAT question: ")

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=f"""
You are an expert SAT tutor.

You MUST follow this format exactly.

Do NOT repeat any section.

Do NOT include TOPIC, EXPLANATION, FINAL ANSWER, or PRACTICE QUESTION more than once.

TOPIC: <one short topic name>

EXPLANATION:
<step-by-step explanation>

FINAL ANSWER:
<final answer only>

PRACTICE QUESTION:
<ONLY ONE new question. Do NOT solve it. Do NOT repeat the format again.>

SAT QUESTION:
{question}
"""
    )

    print("\n--- AI RESPONSE ---\n")

    print(response.output_text)
    
    response_text = response.output_text

    lines = response_text.split("\n")

    topic = ""

    for line in lines:
        if line.startswith("TOPIC:"):
            topic = line.replace("TOPIC:", "").strip()

    print(f"\nDetected Topic: {topic}")

    with open("study_history.txt", "a") as file:
        file.write(f"\nQuestion: {question}\n")
        file.write(response.output_text + "\n")
        file.write("\n" + "=" * 50 + "\n")
    
    again = input("\nAsk another question? (y/n): ")

    if again.lower() != "y":
        break