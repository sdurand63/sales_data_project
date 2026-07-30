import pandas as pd

df = pd.DataFrame({
    "Date": ["12/03/2026", "21/04/2026", "30/07/2026", "29/04/2026"],
    "Product": ["Painkiller - Judas Priest", "Master of Puppets - Metallica", "Hybrid Theory - Linkin Park", "Servant of the Mind - Volbeat"], 
    "Sales": [100, 200, '', 400]
})

print(df)