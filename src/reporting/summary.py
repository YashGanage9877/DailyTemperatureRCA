# import pandas as pd


# def generate_summary(rp_df: pd.DataFrame) -> dict:
#     """
#     Generate fleet-level summary statistics from the RP RCA output.
#     """

#     summary = {

#         "Total_Vehicles": len(rp_df),

#         "Healthy": (rp_df["Health_Status"] == "Healthy").sum(),

#         "Warning": (rp_df["Health_Status"] == "Warning").sum(),

#         "Critical": (rp_df["Health_Status"] == "Critical").sum(),

#         "Average_Max_Temperature":
#             round(rp_df["MaxBatteryTemp"].mean(), 2),

#         "Maximum_Temperature":
#             round(rp_df["MaxBatteryTemp"].max(), 2),

#         "Average_Thermal_Imbalance":
#             round(rp_df["Thermal_Imbalance"].mean(), 2),

#     }

#     return summary
import pandas as pd


def generate_summary(rp_df: pd.DataFrame) -> dict:
    """
    Generate fleet-level summary statistics.
    """

    if rp_df.empty:
        return {
            "Total_Vehicles": 0,
            "Healthy": 0,
            "Warning": 0,
            "Critical": 0,
            "Average_Max_Temperature": 0.0,
            "Maximum_Temperature": 0.0,
            "Average_Thermal_Imbalance": 0.0,
        }

    summary = {
        "Total_Vehicles": len(rp_df),
        "Healthy": (rp_df["Health_Status"] == "Healthy").sum(),
        "Warning": (rp_df["Health_Status"] == "Warning").sum(),
        "Critical": (rp_df["Health_Status"] == "Critical").sum(),
        "Average_Max_Temperature": round(rp_df["MaxBatteryTemp"].mean(), 2),
        "Maximum_Temperature": round(rp_df["MaxBatteryTemp"].max(), 2),
        "Average_Thermal_Imbalance": round(
            rp_df["Thermal_Imbalance"].mean(), 2
        ),
    }

    return summary