import os
import json
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document

DATA_DIR = "data/processed_modules"
DB_DIR = "db/chroma_db"


def load_modules():
    documents = []

    for file in os.listdir(DATA_DIR):
        if file.endswith(".json"):
            with open(os.path.join(DATA_DIR, file), "r") as f:
                module = json.load(f)

                # Extract step text only
                step_texts = [step[1] for step in module["steps"]]

                embed_text = f"""
                Technique: {module['technique_name']}
                Goal: {module['therapeutic_goal']}
                Emotions: {', '.join(module['emotion_targets'])}
                Use Cases: {', '.join(module['use_case_patterns'])}
                Steps: {' '.join(step_texts)}
                """

                # 🔥 SANITIZED METADATA
                clean_metadata = {
                    "technique_name": module["technique_name"],
                    "category": module["category"],
                    "therapeutic_goal": module["therapeutic_goal"],
                    "emotion_targets": ", ".join(module["emotion_targets"]),
                    "use_case_patterns": ", ".join(module["use_case_patterns"]),
                    "steps": " | ".join(step_texts),  # <- flattened
                }

                documents.append(
                    Document(
                        page_content=embed_text,
                        metadata=clean_metadata
                    )
                )

    return documents


def build_vector_db():
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    documents = load_modules()

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=DB_DIR
    )

    vectorstore.persist()
    print("✅ Vector database built successfully.")


if __name__ == "__main__":
    build_vector_db()
