from ml_module.profile_factory import create_demo_profile
from ml_module.personalization_engine import get_personalization_config
from ml_module.prompt_builder import build_prompt
from ml_module.rag_pipeline import MedicalRAG


sample_report = """
Hemoglobin: 10 g/dL (Low)
Vitamin D: 15 ng/mL (Deficient)
Cholesterol: 230 mg/dL (High)
"""


# Load RAG
rag = MedicalRAG("knowledge_base.pkl")
context = rag.retrieve_context(sample_report)


# -------- Profile 1 --------
profile_1 = create_demo_profile("anxious_patient")
config_1 = get_personalization_config(profile_1)
prompt_1 = build_prompt(profile_1, sample_report, context, config_1)

print("\n===== PROMPT FOR ANXIOUS PATIENT =====")
print(prompt_1)


# -------- Profile 2 --------
profile_2 = create_demo_profile("medical_student")
config_2 = get_personalization_config(profile_2)
prompt_2 = build_prompt(profile_2, sample_report, context, config_2)

print("\n===== PROMPT FOR MEDICAL STUDENT =====")
print(prompt_2)
