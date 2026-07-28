from typing import List, Dict, Any

import operator
import pandas as pd

from .rules_rp import CAN_RULES, RCARule, RuleCondition


OPERATORS = {
    ">": operator.gt,
    ">=": operator.ge,
    "<": operator.lt,
    "<=": operator.le,
    "==": operator.eq,
    "!=": operator.ne,
}


class RCAEngine:

    def __init__(self, rules: List[RCARule] = CAN_RULES):
        self.rules = rules

    def evaluate(self, vehicle_data: pd.Series) -> Dict[str, Any]:
        """
        Evaluate one vehicle/event and return the most probable RCA.
        """

        matched_rules = []

        for rule in self.rules:

            matched, evidence = self._evaluate_rule(
                vehicle_data,
                rule,
            )

            if matched:

                matched_rules.append(
                    {
                        "rule": rule,
                        "evidence": evidence,
                    }
                )

        if not matched_rules:

            return {
                "VRN": vehicle_data.get("VRN"),
                "Root_Cause": "No Root Cause Identified",
                "Severity": "Healthy",
                "Confidence": 0,
                "Evidence": [],
            }

        best = max(
            matched_rules,
            key=lambda x: x["rule"].confidence,
        )

        rule = best["rule"]

        return {
        "VRN": vehicle_data.get("VRN"),
        "Rule_ID": rule.id,
        "Root_Cause": rule.root_cause,
        "Severity": rule.severity,
        "BaseConfidence": rule.confidence,
        "MatchedConditions": len(rule.conditions),
        "TotalConditions": len(rule.conditions),
        "Evidence": best["evidence"],
    }

    def _evaluate_rule(
    self,
    vehicle_data: pd.Series,
    rule: RCARule,
):

        evidence = []

        for condition in rule.conditions:

            value = vehicle_data.get(condition.feature)

            if pd.isna(value):
                return False, []

            compare = OPERATORS[condition.operator]

            if not compare(value, condition.threshold):
                return False, []

            evidence.append(
                f"{condition.feature}={value:.2f} "
                f"{condition.operator} {condition.threshold}"
            )

        return True, evidence