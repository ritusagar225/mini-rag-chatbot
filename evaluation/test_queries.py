import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.rag_pipeline import generate_answer

test_questions = [
    "How does Indecimal ensure construction quality?",
    "What pricing packages are available for construction?",
    "What materials are used in the structure specifications?",
    "How does Indecimal handle construction delays?",
    "What is stage-based contractor payment?",
    "What flooring options are available?",
    "What brands are used for cement and steel?",
    "What is included in the maintenance program?",
    "How does Indecimal provide project transparency?",
    "What is the customer journey from inquiry to handover?"
]

print("Running RAG evaluation...\n")

for q in test_questions:
    context, answer, sources = generate_answer(q)

    print("\n==============================")
    print("QUESTION:", q)
    print("\nANSWER:", answer)
    print("\nSOURCES:", sources)