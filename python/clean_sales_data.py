for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Sort data
df = df.sort_values(
    ["order_month", "country", "product_id"]
)

# Export cleaned data
df.to_csv(
    OUTPUT_FILE,
    sep=";",
    index=False,
    encoding="utf-8-sig",
    date_format="%Y-%m-%d"
)

print("Data cleaning completed!")
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(f"Saved to: {OUTPUT_FILE}")
