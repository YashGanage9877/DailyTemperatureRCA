from src.rca.rules_can import CAN_RULES


class CANRCAEngine:

    def __init__(self):
        self.rules = CAN_RULES

    def _evaluate(self, value, operator, threshold):

        if value is None:
            return False

        if operator == ">":
            return value > threshold

        elif operator == ">=":
            return value >= threshold

        elif operator == "<":
            return value < threshold

        elif operator == "<=":
            return value <= threshold

        elif operator == "==":
            return value == threshold

        return False

    def run(self, features):

        for rule in self.rules:

            evidence = []

            matched = True

            for condition in rule.conditions:

                value = features.get(condition.feature)

                if not self._evaluate(
                    value,
                    condition.operator,
                    condition.threshold,
                ):
                    matched = False
                    break

                evidence.append(
                    f"{condition.feature} "
                    f"{condition.operator} "
                    f"{condition.threshold}"
                )

            if matched:

                return {

                    "Rule_ID": rule.id,

                    "Root_Cause": rule.root_cause,

                    "Severity": rule.severity,

                    "Confidence": rule.confidence,

                    "Evidence": evidence,

                }

        return {

            "Rule_ID": "CAN000",

            "Root_Cause": "Unknown",

            "Severity": "Healthy",

            "Confidence": 0,

            "Evidence": [],

        }