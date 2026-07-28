from __future__ import annotations

from typing import Dict, Any


class ConfidenceEngine:
    """
    Calculates the final confidence score for an RCA prediction.
    """

    def __init__(
        self,
        minimum_confidence: float = 0.0,
        maximum_confidence: float = 100.0,
    ):

        self.minimum_confidence = minimum_confidence
        self.maximum_confidence = maximum_confidence

    def calculate(
        self,
        rca_result: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Calculate final confidence score.

        Parameters
        ----------
        rca_result : dict
            Output from RCAEngine.

        Returns
        -------
        dict
            RCA result with updated confidence.
        """

        if not rca_result:

            return rca_result

        base_confidence = float(
            rca_result.get("BaseConfidence", 0)
        )

        matched = rca_result.get(
            "MatchedConditions",
            0,
        )

        total = max(
            rca_result.get(
                "TotalConditions",
                1,
            ),
            1,
        )

        missing = len(
            rca_result.get(
                "MissingSignals",
                [],
            )
        )

        data_quality = float(
            rca_result.get(
                "DataQuality",
                100,
            )
        )

        # ------------------------------------
        # Rule Match Score
        # ------------------------------------

        rule_score = matched / total

        # ------------------------------------
        # Missing Signal Penalty
        # ------------------------------------

        missing_penalty = 0.05 * missing

        # ------------------------------------
        # Data Quality Score
        # ------------------------------------

        quality_score = data_quality / 100

        confidence = (
            base_confidence
            * rule_score
            * quality_score
        )

        confidence *= max(
            0,
            1 - missing_penalty,
        )

        confidence = max(
            self.minimum_confidence,
            min(
                confidence,
                self.maximum_confidence,
            ),
        )

        rca_result["Confidence"] = round(
            confidence,
            2,
        )

        rca_result["RuleMatchScore"] = round(
            rule_score,
            2,
        )

        rca_result["DataQualityScore"] = round(
            quality_score,
            2,
        )

        rca_result["MissingSignalPenalty"] = round(
            missing_penalty,
            2,
        )

        return rca_result