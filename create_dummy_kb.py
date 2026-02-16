import pickle

medical_chunks = [
    "Hemoglobin is a protein in red blood cells that carries oxygen. Normal adult range is 12-16 g/dL.",
    "HbA1c measures average blood sugar over 2-3 months. Above 6.5% indicates diabetes.",
    "Fasting glucose normal range is 70-99 mg/dL.",
    "TSH controls thyroid hormone production. Normal range is 0.4 to 4.0 mIU/L.",
    "Cholesterol below 200 mg/dL is considered healthy."
]

with open("knowledge_base.pkl", "wb") as f:
    pickle.dump(medical_chunks, f)

print("Dummy knowledge base created")
