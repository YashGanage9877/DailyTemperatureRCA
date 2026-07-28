# import pandas as pd

# from src.utils.logger import logger


# def merge_reports(rp_df, mmi_df):
#     """
#     Merge RP and MMI reports.

#     Returns
#     -------
#     common_df
#     rp_only_df
#     mmi_only_df
#     """

#     merged = pd.merge(
#         rp_df,
#         mmi_df,
#         on=["VRN", "Date"],
#         how="outer",
#         indicator=True,
#         suffixes=("_RP", "_MMI"),
#     )

#     common_df = merged[merged["_merge"] == "both"].copy()

#     rp_only_df = merged[merged["_merge"] == "left_only"].copy()

#     mmi_only_df = merged[merged["_merge"] == "right_only"].copy()

#     logger.info(f"Common Vehicles : {len(common_df)}")

#     logger.info(f"RP Only Vehicles : {len(rp_only_df)}")

#     logger.info(f"MMI Only Vehicles : {len(mmi_only_df)}")

#     return common_df, rp_only_df, mmi_only_df