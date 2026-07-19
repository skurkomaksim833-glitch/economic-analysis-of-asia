import pandas as pd
import numpy
import statistics
import matplotlib.pyplot as plt
import seaborn as sns
import os
os.makedirs("../research3/tables", exist_ok=True)
os.makedirs("../research3/graphs", exist_ok=True)

tuble3 = pd.read_csv("../data/cleaned_data.csv")
tuble3 = tuble3.sort_values(["Country Name", "Year"])
avtub = tuble3.groupby("Country Name").mean(numeric_only=True).reset_index()
avtub = avtub.drop(columns="Year")
countries = avtub["Country Name"].tolist()

#Анализ устойчивости стран Азии к кризисам, анализ волатильности их экономики
# и сравнение по этим критериям между собой!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#Анализ ВВП для каждой страны по годам

def growGDP(country):
    tuble_country = tuble3.copy()
    tuble_country = tuble_country[["Country Name", "Year", "GDP, PPP|"]]
    tuble_country = tuble_country[tuble_country["Country Name"] == country]
    tuble_country["Year"] = tuble_country["Year"].astype(int)
    tuble_country = tuble_country.sort_values("Year")
    plt.figure(figsize=(10, 6))
    plt.plot(tuble_country["Year"], tuble_country["GDP, PPP|"])
    plt.title(f"Динамика ВВП {country}")
    plt.ylabel("GDP, PPP|")
    plt.xlabel("Year")
    plt.grid(True)
    b = f"../research3/graphs/DynamicGDP_{country}.png"
    plt.savefig(b, dpi=300, bbox_inches="tight")

for country in countries:
    growGDP(country)

#Сравнение устойчивости экономик по метрикам
growth = tuble3.groupby("Country Name")["GDP, PPP|"].pct_change()

volatility = growth.groupby(tuble3["Country Name"]).std()

anti_growth_count = (growth < 0).groupby(tuble3["Country Name"]).sum()

step_stability = 1 / (growth.groupby(tuble3["Country Name"]).std() + 1e-9)

avg_growth = growth.groupby(tuble3["Country Name"]).mean()

recovery_speed = growth[growth > 0].groupby(tuble3["Country Name"]).mean()


metrics = pd.DataFrame({
    "Volatility": volatility,
    "Bad Years": anti_growth_count,
    "Avg Stability": avg_growth,
    "Step Stability": step_stability,
    "Recovery Speed": recovery_speed
})
metrics = metrics.fillna(0)

metrics["Stability Index"] = (
    metrics["Step Stability"] * 0.35 +
    metrics["Recovery Speed"] * 0.25 +
    (1 / (metrics["Volatility"] + 1e-9)) * 0.25 +
    (1 / (metrics["Bad Years"] + 1)) * 0.15
)

metrics = metrics.reset_index()
metrics.to_csv("../research3/tables/METRICS.csv", index=False)
top_country = metrics.sort_values("Stability Index", ascending=False).head(10)

#Лидеры Азии по индексу стабильности
plt.figure(figsize=(10, 6))
plt.barh(top_country["Country Name"], top_country["Stability Index"])
plt.gca().invert_yaxis()
plt.title("Top 10 most stable countries")
plt.savefig("../research3/graphs/StableCountries_top10.png", dpi=300, bbox_inches="tight")

plt.figure(figsize=(10, 7))
plt.scatter(metrics["Volatility"], metrics["Stability Index"])
for _, country in metrics.iterrows():
    plt.text(
        country["Volatility"],
        country["Stability Index"],
        country["Country Name"],
        fontsize=8
    )
plt.xlabel("Volatility")
plt.ylabel("Stability Index")
plt.title("Risk vs Stability")
plt.grid(True)
plt.savefig("../research3/graphs/Risk_vs_Stability.png", dpi=300, bbox_inches="tight")

#Корреляция метрик (heatmap)
metrics_withoutname = metrics.drop("Country Name", axis=1)
plt.figure(figsize=(8, 6))
sns.heatmap(metrics_withoutname.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation between Stability Metrics")
plt.savefig("../research3/graphs/Correlation_Metrics.png", dpi=300, bbox_inches="tight")

#Страны в кризисы 2008 и 2020
df = tuble3.sort_values(["Country Name", "Year"])
df['Year'].apply(int)
def crisis_drop(df, year):
    crisis = df[df["Year"] == year]
    prev = df[df["Year"] == year - 1]
    merged = pd.merge(
        crisis,prev,
        on="Country Name",
        suffixes=("_crisis", "_prev")
    )
    merged[f"drop_{year}"] = (
        merged["GDP, PPP|_crisis"] / merged["GDP, PPP|_prev"] - 1
    )
    return merged[["Country Name", f"drop_{year}"]]

def recovery_time(df, year):
    results = []

    for country in df["Country Name"].unique():
        c = df[df["Country Name"] == country]

        base = c[c["Year"] == year - 1]["GDP, PPP|"].values
        if len(base) == 0:
            continue

        base = base[0]

        after = c[c["Year"] > year]

        for _, row in after.iterrows():
            if row["GDP, PPP|"] >= base:
                results.append((country, row["Year"] - year))
                break

    return pd.DataFrame(results, columns=["Country Name", f"Recovery Years_after{year}"])

def crisis_resilience(drop_df, recovery_df, year):
    dfl = drop_df.merge(recovery_df, on="Country Name")
    dfl[f"Resilience Score_{year}"] = (
        1 / (1 + abs(dfl[f"drop_{year}"])) +
        1 / (1 + dfl[f"Recovery Years_after{year}"])
    ) / 2

    return dfl

#Таблица с устойчивостью стран к кризису 2008:
first08 = crisis_drop(df, 2008)
second08 = recovery_time(df, 2008)
al08 = crisis_resilience(first08, second08, 2008)
al08.to_csv("../research3/tables/Stable_2008.csv", index=False)

#Таблица устойчивости стран к кризису 2020:
first20 = crisis_drop(df, 2020)
second20 = recovery_time(df, 2020)
al20 = crisis_resilience(first20, second20, 2020)
al20.to_csv("../research3/tables/Stable_2020.csv", index=False)

#График падения и восстановления 2008
plt.figure(figsize=(10, 7))
plt.scatter(al08["drop_2008"], al08["Recovery Years_after2008"])
for _, country in al08.iterrows():
    plt.text(
        country["drop_2008"],
        country["Recovery Years_after2008"],
        country["Country Name"],
        fontsize=8
    )
plt.xlabel("drop_2008")
plt.ylabel("Recovery Years_after2008")
plt.title("Drop vs Recovery 2008")
plt.grid(True)
plt.savefig("../research3/graphs/Drop_vs_Recovery_2008.png", dpi=300, bbox_inches="tight")

#График падения и восстановления 2020
plt.figure(figsize=(10, 7))
plt.scatter(al20["drop_2020"], al20["Recovery Years_after2020"])
for _, country in al20.iterrows():
    plt.text(
        country["drop_2020"],
        country["Recovery Years_after2020"],
        country["Country Name"],
        fontsize=8
    )
plt.xlabel("drop_2020")
plt.ylabel("Recovery Years_after2020")
plt.title("Drop vs Recovery 2020")
plt.grid(True)
plt.savefig("../research3/graphs/Drop_vs_Recovery_2020.png", dpi=300, bbox_inches="tight")

#Сравнение кризисов 2008 и 2020
merged = pd.merge(al08, al20, on="Country Name")
plt.figure(figsize=(10, 7))
plt.scatter(merged["drop_2008"], merged["drop_2020"])
for _, country in merged.iterrows():
    plt.text(
        country["drop_2008"],
        country["drop_2020"],
        country["Country Name"],
        fontsize=8
    )
plt.xlabel("drop_2008")
plt.ylabel("drop_2020")
plt.title("Drop2008 vs Drop2020")
plt.grid(True)
#Прямая y=x
min_val = min(
    merged["drop_2008"].min(),
    merged["drop_2020"].min()
)
max_val = max(
    merged["drop_2008"].max(),
    merged["drop_2020"].max()
)
plt.plot([min_val, max_val], [min_val, max_val], linestyle="--", color="red")
plt.savefig("../research3/graphs/Drop2008_vs_Drop2020.png", dpi=300, bbox_inches="tight")

al = pd.merge(al08, al20, on="Country Name")
al.to_csv("../research3/tables/Stable_2008+2020.csv", index=False)

#Лидеры по устойчивости в 2008
top_2008 = al08.sort_values("Resilience Score_2008", ascending=False).head(10)
plt.figure(figsize=(10, 6))
plt.barh(top_2008["Country Name"], top_2008["Resilience Score_2008"])
plt.gca().invert_yaxis()
plt.title("Ranking of Resilience Score 2008")
plt.savefig("../research3/graphs/Resilience Score_2008.png", dpi=300, bbox_inches="tight")

#Лидеры по устойчивости в 2020
top_2020 = al20.sort_values("Resilience Score_2020", ascending=False).head(10)
plt.figure(figsize=(10, 6))
plt.barh(top_2020["Country Name"], top_2020["Resilience Score_2020"])
plt.gca().invert_yaxis()
plt.title("Ranking of Resilience Score 2020")
plt.savefig("../research3/graphs/Resilience Score_2020.png", dpi=300, bbox_inches="tight")

