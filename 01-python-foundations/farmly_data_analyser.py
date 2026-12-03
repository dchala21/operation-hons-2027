import pandas as pd
import numpy as np

data = {
    "sensor": ["S01", "S02", "S03", "S01", "S02",
               "S03", "S01", "S02", "S03", "S02"],
    "temperature": [25, 34, 29, np.nan, 36,
                    27, 31, 33, 30, 34],
    "pH": [6.5, 7.2, 6.8, 6.7, np.nan,
           6.9, 6.6, 7.1, 6.8, 7.2],
    "oxygen": [7.1, 6.2, 6.8, 7.0, 5.8,
               np.nan, 6.5, 6.1, 6.7, 6.2]
}

df = pd.DataFrame(data)

print(df.shape)
print(df.isna().sum().sum())
print(df.duplicated().sum())

cleaned_df = df.drop_duplicates()

cleaned_df["temperature"] = cleaned_df["temperature"].fillna(cleaned_df["temperature"].mean())
cleaned_df["pH"] = cleaned_df["pH"].fillna(cleaned_df["pH"].mean())
cleaned_df["oxygen"] = cleaned_df["oxygen"].fillna(cleaned_df["oxygen"].mean())

print(cleaned_df)
print(cleaned_df.shape)
print(cleaned_df.isna().sum().sum())
print(cleaned_df.duplicated().sum())

average_temp_per_sensor = cleaned_df.groupby("sensor")["temperature"].mean()
temps_greater_threshold =  cleaned_df[cleaned_df["temperature"] > 32]
print(average_temp_per_sensor)
print(temps_greater_threshold)


np_data_array = cleaned_df["temperature"].to_numpy()

print(np_data_array.mean())
print(np.std(np_data_array))

cleaned_df.to_csv("01-python-foundations/farmly_cleaned_data.csv", index=False)