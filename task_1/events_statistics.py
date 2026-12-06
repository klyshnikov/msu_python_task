import pandas as pd

pd_table = pd.read_csv("mtesrl_20150626_MD0000600002_stats.txt", sep="\t", skiprows=2, usecols=["EVENT", "AVGTSMR"])

pd_table.isna().sum()

pd_table = pd_table.dropna()
pd_table["AVGTSMR"] = pd_table["AVGTSMR"].astype(int)

pd_table_grouped = pd_table.groupby("EVENT")

for event_name, event_data in pd_table_grouped:
    times = event_data["AVGTSMR"]
    print(
        f"{event_name} min={times.min()} 50%={times.quantile(0.5)} 90%={times.quantile(0.9)} 99%={times.quantile(0.99)} 99.9%={times.quantile(0.999)}"
    )

for event_name, event_data in pd_table_grouped:
    event_data_copy = event_data.copy()
    event_data_copy["ExecTime"] = ((event_data_copy["AVGTSMR"] + 4) // 5) * 5

    table = event_data_copy.groupby("ExecTime", as_index=False).size()
    table.columns = ["ExecTime", "TransNo"]

    table["Weight,%"] = table["TransNo"] / len(event_data_copy) * 100
    table["Percent"] = table["Weight,%"].cumsum()

    print(table.to_string(index=False))
