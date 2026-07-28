# import pandas as pd

# from src.rca.rules import RP_RULES

# def run_rp_rca(df: pd.DataFrame) -> pd.DataFrame:

#     results = []

#     for _, row in df.iterrows():

#         matched_rule = None

#         for rule in RP_RULES:

#             value = row[rule.feature]

#             if rule.operator == ">=" and value >= rule.threshold:
#                 matched_rule = rule
#                 break

#         if matched_rule:

#             results.append({
#                 "VRN": row["VRN"],
#                 "Root_Cause": matched_rule.root_cause,
#                 "Severity": matched_rule.severity,
#                 "Confidence": matched_rule.confidence,
#             })

#         else:

#             results.append({
#                 "VRN": row["VRN"],
#                 "Root_Cause": "Normal",
#                 "Severity": "Healthy",
#                 "Confidence": 100,
#             })

#     return pd.DataFrame(results)
# import operator

# import pandas as pd

# from src.rca.rules import (
#     RP_RULES,
#     HEALTHY_MAX_TEMP,
#     WARNING_MAX_TEMP,
# )

# OPERATORS = {

#     ">=": operator.ge,

#     ">": operator.gt,

#     "<": operator.lt,

#     "<=": operator.le,

#     "==": operator.eq,

# }
# def classify_vehicle(max_temp):

#     if max_temp < HEALTHY_MAX_TEMP:
#         return "Healthy"

#     elif max_temp < WARNING_MAX_TEMP:
#         return "Warning"

#     return "Critical"
# def run_rp_rca(df):

#     results = []

#     for _, row in df.iterrows():

#         status = classify_vehicle(
#             row["MaxBatteryTemp"]
#         )

#         # -----------------------------
#         # Healthy Vehicle
#         # -----------------------------

#         if status == "Healthy":

#             results.append({

#                 "VRN": row["VRN"],

#                 "Health_Status": status,

#                 "Primary_RCA": "No Fault Detected",

#                 "Confidence": 100,

#                 "Matched_Rules": ""
#             })

#             continue

#         # -----------------------------
#         # Warning/Critical
#         # -----------------------------

#         matched = []

#         for rule in RP_RULES:

#             value = row[rule.feature]

#             if OPERATORS[rule.operator](
#                 value,
#                 rule.threshold,
#             ):
#                 matched.append(rule)

#         if matched:

#             primary = max(
#                 matched,
#                 key=lambda x: x.confidence
#             )

#             results.append({

#                 "VRN": row["VRN"],

#                 "Health_Status": status,

#                 "Primary_RCA": primary.root_cause,

#                 "Confidence": primary.confidence,

#                 "Matched_Rules":
#                     ",".join(
#                         r.id for r in matched
#                     )

#             })

#         else:

#             results.append({

#                 "VRN": row["VRN"],

#                 "Health_Status": status,

#                 "Primary_RCA": "Unknown",

#                 "Confidence": 50,

#                 "Matched_Rules": ""

#             })

#     return pd.DataFrame(results)
import operator
import pandas as pd

from src.rca.rules_rp import (
    RP_RULES,
    HEALTHY_MAX_TEMP,
    WARNING_MAX_TEMP,
)

OPERATORS = {
    ">=": operator.ge,
    ">": operator.gt,
    "<": operator.lt,
    "<=": operator.le,
    "==": operator.eq,
}


def classify_vehicle(max_temp):

    if max_temp < HEALTHY_MAX_TEMP:
        return "Healthy"

    elif max_temp < WARNING_MAX_TEMP:
        return "Warning"

    return "Critical"


def run_rp_rca(df):

    results = []

    for _, row in df.iterrows():

        status = classify_vehicle(row["MaxBatteryTemp"])

        result = row.to_dict()

        # ---------------- Healthy ----------------

        if status == "Healthy":

            result.update({

                "Health_Status": status,

                "Primary_RCA": "No Fault Detected",

                "Confidence": 100,

                "Matched_Rules": ""

            })

            results.append(result)

            continue

        # ---------------- Warning / Critical ----------------

        matched = []

        for rule in RP_RULES:

            value = row[rule.feature]

            if OPERATORS[rule.operator](value, rule.threshold):

                matched.append(rule)

        if matched:

            primary = max(
                matched,
                key=lambda r: r.confidence
            )

            result.update({

                "Health_Status": status,

                "Primary_RCA": primary.root_cause,

                "Confidence": primary.confidence,

                "Matched_Rules": ",".join(
                    r.id for r in matched
                )

            })

        else:

            result.update({

                "Health_Status": status,

                "Primary_RCA": "Unknown",

                "Confidence": 50,

                "Matched_Rules": ""

            })

        results.append(result)

    return pd.DataFrame(results)