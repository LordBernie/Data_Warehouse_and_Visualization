import pandas as pd
import re
import os

folder_script = os.path.dirname(os.path.abspath(__file__))

input_file = os.path.join(folder_script, "")
output_file = os.path.join(folder_script, "")

def clean_song_name(song):
    song = str(song)

    patterns = [
        r"\s*\(feat\.?.*?\)",
        r"\s*\[feat\.?.*?\]",
        r"\s*feat\.?\s+.*",
        r"\s*ft\.?\s+.*",

        r"\s*-\s*remaster(?:ed)?(?:\s*\d{2,4})?.*",
        r"\s*\(.*?remaster(?:ed)?.*?\)",
        r"\s*\[.*?remaster(?:ed)?.*?\]",

        r"\s*-\s*mix.*",
        r"\s*\(.*?mix.*?\)",
        r"\s*\[.*?mix.*?\]",

        r"\s*-\s*(live|edit|version|mono|stereo|extended).*",
        r"\s*\((live|edit|version|mono|stereo|extended).*?\)",
        r"\s*\[(live|edit|version|mono|stereo|extended).*?\]",
    ]

    for pattern in patterns:
        song = re.sub(pattern, "", song, flags=re.IGNORECASE)

    song = re.sub(r"\s+", " ", song).strip()

    return song

df = pd.read_csv(input_file)

if "name" in df.columns:
    
    og_name = df["name"].astype(str).copy()
    
    df["name"] = df["name"].apply(clean_song_name)
    
    count_songs = (og_name != df["name"]).sum()
    
    print(f"Total: {len(df)}")
    print(f"Cleaned songs: {count_songs}")
    print(f"% Cleaned: {(count_songs / len(df) * 100):.2f}%")
else:
    print("Error")

print(f"Saving in: {output_file}")
df.to_csv(output_file, index=False)