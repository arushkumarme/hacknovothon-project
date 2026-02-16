from ml_module.confidence_scorer import ConfidenceScorer
from ml_module.rag_pipeline import MedicalRAG


sample_report = """
Hemoglobin: 10 g/dL (Low)
Vitamin D: 15 ng/mL (Deficient)
Cholesterol: 230 mg/dL (High)
"""

sample_explanation = """
Your hemoglobin level is lower than normal which indicates anemia.
Vitamin D deficiency can affect bone strength.
High cholesterol increases cardiovascular risk.
"""

rag = MedicalRAG("knowledge_base.pkl")
context = rag.retrieve_context(sample_report)

scorer = ConfidenceScorer()

result = scorer.calculate_confidence(
    sample_report,
    sample_explanation,
    context
)

print("\n===== Confidence Score =====")
print(result)
