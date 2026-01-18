import pandas as pd
import numpy as np

seg_df = pd.read_csv("test_output.seg", sep="\t", header=None)

seg_df.columns = [
    "person1",
    "person2",
    "chromosome",
    "start_position_bp",
    "end_position_bp",
    "ibd_num",
    "ibd_start_cm",
    "ibd_end_cm",
    "ibd_length_cm",
]

breakpoints_df = pd.read_csv("results/ibd_breakpoints_analysis.csv", sep=",")

results = []

for _, row in breakpoints_df.iterrows():
    row_results = []

    for person_a in row["group_a"].split(","):
        for person_b in row["group_b"].split(","):
            seg_row = seg_df[(seg_df["person1"] == person_a) & (seg_df["person2"] == person_b)]

            if len(seg_row) > 0 and seg_row.iloc[0]["ibd_end_cm"] == row["breakpoint_cm"]:
                row_results.append(True)
            else:
                row_results.append(False)

    if sum(row_results) == len(row_results):
        results.append(True)

print(sum(results) == len(results))