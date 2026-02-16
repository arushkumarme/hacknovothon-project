from ml_module.patient_profile_schema import PatientProfile


def get_personalization_config(profile: PatientProfile):

    tone_map = {
        "high": "reassuring and calming",
        "medium": "supportive",
        "low": "neutral and informational"
    }

    literacy_map = {
        "low": "Use simple language and analogies",
        "medium": "Balanced medical explanation",
        "high": "Use technical medical terminology"
    }

    return {
        "tone": tone_map.get(profile.anxiety_level, "neutral"),
        "style": literacy_map.get(profile.medical_knowledge_level, "balanced"),
        "explanation_level": profile.explanation_level
    }
