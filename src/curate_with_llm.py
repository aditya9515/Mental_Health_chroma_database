import os
import json
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

RAW_DIR = "data/raw_sources"
OUT_DIR = "data/processed_modules"

llm = ChatOllama(model="qwen2.5:7b-instruct", format="json")

prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a CBT knowledge structuring assistant.

Convert the provided CBT educational text into structured JSON with fields:
- technique_name
- category (always CBT)
- therapeutic_goal
- emotion_targets (list)
- use_case_patterns (list)
- steps (list) of form (step_number, description)
- contraindications (list)
- escalate_if (list) conditions to escalate to advance approch
- source_reference

Return STRICT JSON only.The same structire should be followed as mentoned.
if you are unable to extract a field, give a generalized term for it.
Never leave a field empty. If information is missing, use "NAN".
Do not invent techniques not present in text.
"""),
    ("human", "{input_text}")
])


def process_file(filename):
    with open(os.path.join(RAW_DIR, filename), "r", encoding="utf-8") as f:
        text = f.read()

    messages = prompt.format_messages(input_text=text)
    response = llm.invoke(messages)

    try:
        structured_json = json.loads(response.content)

        out_path = os.path.join(
            OUT_DIR,
            filename.replace(".txt", ".json")
        )

        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(structured_json, f, indent=4)

        print(f"✅ Processed {filename}")

    except Exception as e:
        print("❌ JSON parsing failed:", e)
        print(response.content)


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)

    for file in os.listdir(RAW_DIR):
        if file.endswith(".txt"):
            process_file(file)
