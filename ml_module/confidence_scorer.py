import re


class ConfidenceScorer:

    # -------- Evidence Strength --------
    def evidence_score(self, rag_context):

        if not rag_context:
            return 0

        scores = [item["relevance_score"] for item in rag_context]
        avg_score = sum(scores) / len(scores)

        return min(avg_score, 1.0)

    # -------- Language Certainty --------
    def language_certainty_score(self, explanation):

        uncertain_words = [
            "may", "might", "possible", "possibly",
            "could", "suggests", "likely"
        ]

        explanation_lower = explanation.lower()

        uncertain_count = sum(
            explanation_lower.count(word) for word in uncertain_words
        )

        penalty = min(uncertain_count * 0.1, 0.5)

        return max(1.0 - penalty, 0)

    # -------- Coverage Score --------
    def coverage_score(self, report, explanation):

        findings = re.findall(r"[A-Za-z ]+:.*?\(.*?\)", report)

        if not findings:
            return 1

        explained = 0

        explanation_lower = explanation.lower()

        for finding in findings:
            key_term = finding.split(":")[0].strip().lower()

            if key_term in explanation_lower:
                explained += 1

        return explained / len(findings)

    # -------- Final Hybrid Score --------
    def calculate_confidence(self, report, explanation, rag_context):

        evidence = self.evidence_score(rag_context)
        language = self.language_certainty_score(explanation)
        coverage = self.coverage_score(report, explanation)

        final_score = (
                0.4 * evidence +
                0.3 * language +
                0.3 * coverage
        )

        return {
            "confidence_score": round(final_score * 100, 2),
            "breakdown": {
                "evidence_strength": round(evidence * 100, 2),
                "language_certainty": round(language * 100, 2),
                "coverage": round(coverage * 100, 2)
            }
        }
