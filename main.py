import pandas as pd

df = pd.DataFrame({
    "Date": ["12/04/2026", "21/04/2026", "02/05/2026", "29/04/2026", "15/05/2026", "22/05/2026", "30/05/2026", "05/06/2026", "12/06/2026", "20/06/2026"],
    "Product": ["Painkiller", "Master of Puppets", "Hybrid Theory", "Servant of the Mind", "The Number of the Beast", "Load", "Pyromania", "Risk", "...And Justice for All", "Vitalogy"], 
    "Artist": ["Judas Priest", "Metallica", "Linkin Park", "Volbeat", "Iron Maiden", "Metallica", "Def Leppard", "Megadeth", "Metallica", "Pearl Jam"],
    "Sales": [100, 200, None, 400, 300, None, 100, 300, 200, 200]
})

df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%Y')
df['Sales'] = df['Sales'].fillna(df['Sales'].median())
df['Sales'] = df['Sales'].astype(int)

print(df)

df.to_csv("music_sales.csv", index=False)