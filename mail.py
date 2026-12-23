import pandas as pd
data = {
    "text": [
        "you won 1 cr",
        "you have a g-meet 7pm to 8pm",
        None,
        "you have been shortlisted for ads company",
        "AI CHAT BOT project submission is tomorrow"
    ],
    "label": [
        "spam",
        "ham",
        "spam",
        "spam",
        "spam"
    ]
}
df = pd.DataFrame(data)
print("FIRST 5 ROWS")
print(df.head())
print("\nLAST 3 ROWS")
print(df.tail(3))
print("\nDATASET INFORMATION")
df.info()
print("\nDATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print("\nCHECK NULL VALUES")
print(df.isnull())
