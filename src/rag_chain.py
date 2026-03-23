from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from src.retriever import get_retriever

llm = ChatOllama(model="llama3")


retriever = get_retriever()

prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a supportive CBT-based mental wellness assistant.

- Do not diagnose.
- Reflect emotions empathetically.
- Use retrieved CBT technique properly.
- Escalate if user expresses self-harm.
"""),
    ("human", """
User message:
{user_input}

Relevant CBT modules:
{context}

Respond in structured therapeutic format.
""")
])


def run_rag(user_input: str):
    docs = retriever.invoke(user_input)

    context = "\n\n".join([doc.page_content for doc in docs])

    messages = prompt.format_messages(
        user_input=user_input,
        context=context
    )

    response = llm.invoke(messages)
    return response.content
