from ml_module.llm_interface import MedicalLLM

llm = MedicalLLM()

prompt = "Explain what hemoglobin means in simple language."

result = llm.generate_explanation(prompt)

print(result)
