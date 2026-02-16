from ml_module.hallucination_guard import HallucinationGuard
from ml_module.rag_pipeline import MedicalRAG


sample_report = """
Hemoglobin: 10 g/dL (Low)
Vitamin D: 15 ng/mL (Deficient)
Cholesterol: 230 mg/dL (High)
"""

sample_explanation = """
Your hemoglobin is low which suggests anemia.
Vitamin D deficiency can affect bone health.
High cholesterol increases heart disease risk.
"""

rag = MedicalRAG("knowledge_base.pkl")
context = rag.retrieve_context(sample_report)

guard = HallucinationGuard()

result = guard.evaluate(
    sample_report,
    sample_explanation,
    context
)

print("\n===== Safety Evaluation =====")
print(result)
