# This will clean the raw data by removing null values and duplicates
def loadh(file_path):
    import pandas as pd

    # Load the data from the specified file path
    data = pd.read_csv(file_path)

    # Remove null values
    data_cleaned = data.dropna()

    # Remove duplicate rows
    data_cleaned = data_cleaned.drop_duplicates()

    return data_cleaned
#Filling in the missing quantities 
def handle_missing_values(df):
    df["prodname"] = df["prodname"].str.strip()
    df[category] = df[category].str.strip()
    df[qty] = df[qty].fillna(0)
    df = df.dropna(subset= ["price"])
    return df
if __name__ == "__main__":
    df = load_data("data/raw/sales_data.csv")
    df = clean_column_names(df)
    df = handle_missing_values(df)
    df = remove_invalid_rows(df)
    df.to_csv("data/cleaned/sales_data_cleaned.csv", index=False)
    print("cleaning complete. First few rows of cleaned data:")
    print(df.head())
    