import pandas as pd

df = pd.DataFrame({
    "Date": ["12/03/2026", "21/04/2026", "30/07/2026", "29/04/2026"],
    "Product": ["Painkiller - Judas Priest", "Master of Puppets - Metallica", "Hybrid Theory - Linkin Park", "Servant of the Mind - Volbeat"], 
    "Sales": [100, 200, None, 400]
})

df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%Y')
df['Sales'] = df['Sales'].fillna(df['Sales'].median())
df['Sales'] = df['Sales'].astype(int)

print(df)

df.to_csv("music_sales.csv", index=False)