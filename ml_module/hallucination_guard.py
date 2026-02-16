class HallucinationGuard:

    # -------- Evidence Alignment --------
    def evidence_alignment(self, explanation, rag_context):

        context_text = " ".join([item["text"] for item in rag_context]).lower()
        explanation_text = explanation.lower()

        matched = 0
        total_sentences = len(explanation.split("."))

        for sentence in explanation.split("."):
            sentence = sentence.strip().lower()

            if not sentence:
                continue

            if any(word in context_text for word in sentence.split()):
                matched += 1

        if total_sentences == 0:
            return 0

        return matched / total_sentences

    # -------- Forbidden Claims --------
    def forbidden_claims_check(self, explanation):

        forbidden_phrases = [
            "you have",
            "you are diagnosed with",
            "take this medicine",
            "you must take",
            "this treatment will cure"
        ]

        explanation_lower = explanation.lower()

        violations = [
            phrase for phrase in forbidden_phrases
            if phrase in explanation_lower
        ]

        return violations

    # -------- Contradiction Check --------
    def contradiction_check(self, report, explanation):

        contradictions = []

        report_lower = report.lower()
        explanation_lower = explanation.lower()

        if "low" in report_lower and "normal" in explanation_lower:
            contradictions.append("Possible contradiction: Report shows LOW but explanation says NORMAL")

        if "high" in report_lower and "normal" in explanation_lower:
            contradictions.append("Possible contradiction: Report shows HIGH but explanation says NORMAL")

        return contradictions

    # -------- Final Safety Evaluation --------
    def evaluate(self, report, explanation, rag_context):

        evidence_score = self.evidence_alignment(explanation, rag_context)
        forbidden = self.forbidden_claims_check(explanation)
        contradictions = self.contradiction_check(report, explanation)

        safety_pass = (
                evidence_score > 0.5 and
                len(forbidden) == 0 and
                len(contradictions) == 0
        )

        return {
            "safe": safety_pass,
            "evidence_alignment": round(evidence_score * 100, 2),
            "forbidden_claims": forbidden,
            "contradictions": contradictions
        }
