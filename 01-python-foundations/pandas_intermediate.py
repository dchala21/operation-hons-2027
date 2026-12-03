import pandas as pd
import numpy as np

data = {
    "sensor": ["S01", "S02", "S01", "S03", "S02", "S03", "S01", "S02"],
    "temperature": [24, 31, np.nan, 35, 33, 28, 32, 31],
    "pH": [6.5, 7.1, 6.8, np.nan, 7.2, 6.9, 6.7, 7.1],
    "oxygen": [7.2, 6.8, 7.0, 5.9, np.nan, 6.5, 6.3, 6.8]
}

df = pd.DataFrame(data)

filled_df = df.copy()

filled_df["temperature"] = filled_df["temperature"].fillna(
    filled_df["temperature"].mean()
)


filled_df["pH"] = filled_df["pH"].fillna(
    filled_df["pH"].mean()
)


filled_df["oxygen"] = filled_df["oxygen"].fillna(
    filled_df["oxygen"].mean()
)


cleaned_df = filled_df.drop_duplicates()

print(cleaned_df.groupby("sensor")["temperature"].mean())
print(cleaned_df.groupby("sensor")["pH"].mean())
print(cleaned_df.groupby("sensor")["temperature"].max())
print(cleaned_df.groupby("sensor")["oxygen"].min())


