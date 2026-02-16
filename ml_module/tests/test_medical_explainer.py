from ml_module.medical_explainer import MedicalExplainer
from ml_module.profile_factory import create_demo_profile


sample_report = """
Hemoglobin: 10 g/dL (Low)
Vitamin D: 15 ng/mL (Deficient)
Cholesterol: 230 mg/dL (High)
"""

# Create demo patient
profile = create_demo_profile("anxious_patient")

explainer = MedicalExplainer("knowledge_base.pkl")

result = explainer.explain_report(sample_report, profile)

print("\n===== FINAL AI OUTPUT =====\n")
print(result)
