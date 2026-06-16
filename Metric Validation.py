import pandas as pd
import numpy as np
import os

folder_script = os.path.dirname(os.path.abspath(__file__))
path_clean = os.path.join(folder_script, "")
path_hot = os.path.join(folder_script, "")

df_clean = pd.read_csv(path_clean, sep=",")
df_hot = pd.read_csv(path_hot, sep=";")

spotify_metrics = [
    'danceability', 'energy', 'key', 'loudness', 'mode',
    'speechiness', 'acousticness', 'instrumentalness',
    'liveness', 'valence', 'tempo'
]

df_merged = pd.merge(df_hot, df_clean, on="track_id", suffixes=('_hot', '_clean'))

for metric in spotify_metrics:
    if f"{metric}_hot" in df_merged.columns and f"{metric}_clean" in df_merged.columns:
        df_merged[f"{metric}_hot"] = pd.to_numeric(df_merged[f"{metric}_hot"], errors='coerce')
        df_merged[f"{metric}_clean"] = pd.to_numeric(df_merged[f"{metric}_clean"], errors='coerce')

All_errors = pd.DataFrame()

for metric in spotify_metrics:
    col_hot = f"{metric}_hot"
    col_clean = f"{metric}_clean"
    
    if col_hot in df_merged.columns and col_clean in df_merged.columns:
        null_hot = df_merged[col_hot].isna()
        null_clean = df_merged[col_clean].isna()

        values_hot = df_merged[col_hot].fillna(-999)
        values_clean = df_merged[col_clean].fillna(-999)
        
        mismatch_mask = ~np.isclose(values_hot, values_clean, atol=0.01) & ~(null_hot | null_clean)
        
        discrepancies = df_merged[mismatch_mask].copy()
        
        if not discrepancies.empty:
            discrepancies['Metrica_Sbagliata'] = metric
            columns_to_save = ['track_id', 'Song', 'Artist', col_hot, col_clean, 'WrongMetric']
            discrepancies = discrepancies[columns_to_save]
            
            All_errors = pd.concat([All_errors, discrepancies], ignore_index=True)

path_report = os.path.join(folder_script, "Report_Discrepancies.csv")

if not All_errors.empty:
    All_errors.to_csv(path_report, index=False, sep=";")
    print(f"Found {len(All_errors)}.")
    print(f"Report: {path_report}")
else:
    print("OK")