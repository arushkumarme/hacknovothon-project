from ml_module.rag_pipeline import MedicalRAG


sample_report = """
Hemoglobin: 10 g/dL (Low)
Vitamin D: 15 ng/mL (Deficient)
Cholesterol: 230 mg/dL (High)
"""


# Initialize RAG
rag = MedicalRAG("knowledge_base.pkl")

# Retrieve context
context = rag.retrieve_context(sample_report)

print("\n===== RAG Retrieved Context =====")

for item in context:
    print("\nText:", item["text"])
    print("Relevance Score:", item["relevance_score"])
