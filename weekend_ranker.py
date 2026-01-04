import pandas as pd

def rank_places():
    df = pd.read_csv("travel_data.csv")

    df["Distance_Score"] = 1 / df["Distance"]
    df["Rating_Score"] = df["Rating"] / 5
    df["Popularity_Score"] = df["Popularity"] / 100

    df["Final_Score"] = (
        0.4 * df["Distance_Score"] +
        0.4 * df["Rating_Score"] +
        0.2 * df["Popularity_Score"]
    )

    ranked = df.sort_values(by="Final_Score", ascending=False)
    print(ranked[["City", "Final_Score"]].head(5))


rank_places()
