import pandas as pd
import re
from docx import Document
from docx.shared import Inches
import os

# ======= Step 1. Load mechanism Excel =======
df_mech = pd.read_excel("mechanism_titles.xlsx")

# ======= Step 2. Load and parse AI-generated data =======
with open("all_titles.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Extract titles and points
pattern = r"\*\*(\d+)\.\s*(.*?)\*\*[\s\S]*?\*\s*(.*?)\n\*\s*(.*?)\n\*\s*(.*?)\n"
matches = re.findall(pattern, text)

# Create a DataFrame with +1 numbering (to match Num+1)
ai_data = []
for num, title, p1, p2, p3 in matches:
    ai_data.append({
        "Num": int(num) - 1,   # this shifts AI numbering to match mechanism Num
        "AI_Title": title.strip(),
        "Point1": p1.strip(),
        "Point2": p2.strip(),
        "Point3": p3.strip()
    })

df_ai = pd.DataFrame(ai_data)

# ======= Step 3. Merge both datasets based on Num =======
merged = pd.merge(df_mech, df_ai, on="Num", how="left")

# ======= Step 4. Save merged Excel =======
merged.to_excel("Mechanisms_Final.xlsx", index=False)
print("✅ Saved merged Excel as Mechanisms_Final.xlsx")