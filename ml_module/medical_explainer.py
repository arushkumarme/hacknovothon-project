from ml_module.rag_pipeline import MedicalRAG
from ml_module.personalization_engine import get_personalization_config
from ml_module.prompt_builder import build_prompt
from ml_module.llm_interface import generate_response
from ml_module.confidence_scorer import ConfidenceScorer
from ml_module.hallucination_guard import HallucinationGuard


class MedicalExplainer:

    def __init__(self, knowledge_base_path):

        # Initialize modules
        self.rag = MedicalRAG(knowledge_base_path)
        self.confidence_scorer = ConfidenceScorer()
        self.hallucination_guard = HallucinationGuard()

    def explain_report(self, report_text, patient_profile):

        # -------- Step 1: RAG Retrieval --------
        rag_context = self.rag.retrieve_context(report_text)

        # -------- Step 2: Personalization --------
        personalization_config = get_personalization_config(patient_profile)

        # -------- Step 3: Prompt Building --------
        prompt = build_prompt(
            patient_profile,
            report_text,
            rag_context,
            personalization_config
        )

        # -------- Step 4: LLM Explanation --------
        explanation = generate_response(prompt)

        # -------- Step 5: Confidence Scoring --------
        confidence_result = self.confidence_scorer.calculate_confidence(
            report_text,
            explanation,
            rag_context
        )

        # -------- Step 6: Hallucination Guard --------
        safety_result = self.hallucination_guard.evaluate(
            report_text,
            explanation,
            rag_context
        )

        # -------- Final Output --------
        return {
            "explanation": explanation,
            "confidence_score": confidence_result["confidence_score"],
            "confidence_breakdown": confidence_result["breakdown"],
            "safety_status": safety_result["safe"],
            "safety_details": safety_result
        }
