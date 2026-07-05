import pandas as pd


def clean_data(data_list):
    df = pd.DataFrame(data_list)
    df["temperature"] = df["temperature"].str.replace("℃", "").str.strip()
    df["temperature"] = pd.to_numeric(df["temperature"])
    df["weather"] = df["weather"].str.strip()
    print(f"数据清洗完成，共 {len(df)} 条记录")
    return df