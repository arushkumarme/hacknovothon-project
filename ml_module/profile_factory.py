from ml_module.patient_profile_schema import PatientProfile


def create_demo_profile(profile_type="anxious_patient"):

    if profile_type == "anxious_patient":
        return PatientProfile(
            patient_id="P001",
            age=50,
            gender="male",
            medical_knowledge_level="low",
            anxiety_level="high",
            existing_conditions=["diabetes"],
            language_preference="english",
            explanation_level="simple"
        )

    if profile_type == "medical_student":
        return PatientProfile(
            patient_id="P002",
            age=22,
            gender="female",
            medical_knowledge_level="high",
            anxiety_level="low",
            existing_conditions=[],
            language_preference="english",
            explanation_level="detailed"
        )
