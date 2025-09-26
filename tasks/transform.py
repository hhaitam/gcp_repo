import pandas as pd

def transform():
    df = pd.read_csv("tasks/covid.csv")
    df2 = df[["location","new_cases"]]
    df2.to_csv("tasks/covid_clean.csv", index=False)
    print("Transformation complete")
