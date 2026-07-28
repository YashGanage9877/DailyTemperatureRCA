import operator


OPERATORS = {
    "==": operator.eq,
    "!=": operator.ne,
    ">": operator.gt,
    ">=": operator.ge,
    "<": operator.lt,
    "<=": operator.le,
}


class RuleEvaluator:

    @staticmethod
    def evaluate(rule, features):

        matched_conditions = 0

        for condition in rule.conditions:

            value = features.get(condition.feature)

            if value is None:
                return False

            compare = OPERATORS[condition.operator]

            if compare(value, condition.threshold):
                matched_conditions += 1
            else:
                return False

        return matched_conditions == len(rule.conditions)