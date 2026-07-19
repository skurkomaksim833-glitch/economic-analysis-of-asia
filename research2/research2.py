import numpy as np
import pandas as pd
import numpy
import statistics
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler
import os
os.makedirs("../research2/tables", exist_ok=True)
os.makedirs("../research2/graphs", exist_ok=True)

tuble2 = pd.read_csv("../data/cleaned_data.csv")
avtub = tuble2.groupby("Country Name").mean(numeric_only=True)
avtub = avtub.drop(columns="Year")

#Профили лидеров Азии и их сравнительный анализ!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


data = avtub.copy()
cols = [
    "GDP, PPP|",
    "GDP, %|",
    "Exports|",
    "FDI|",
    "Reserves|",
    "Debt stocks|"
]
data[cols] = data[cols].fillna(data[cols].median())
scaler = MinMaxScaler()
data[cols] = scaler.fit_transform(data[cols])

data["Debt stocks|"] = 1 - data["Debt stocks|"]
data["Leader Index"] = (
    0.30 * data["GDP, PPP|"] +
    0.20 * data["GDP, %|"] +
    0.15 * data["Exports|"] +
    0.15 * data["FDI|"] +
    0.10 * data["Reserves|"] +
    0.10 * data["Debt stocks|"]
)
leader_ranking = (
    data.groupby("Country Name")["Leader Index"]
    .mean()
    .sort_values(ascending=False).reset_index()
)
leader_ranking = leader_ranking.round(3)
leader_ranking.to_csv("../research2/tables/leader_ranking.csv", index=False)

top2024_Lead10 = leader_ranking.head(10)
plt.figure(figsize=(10, 6))
plt.barh(top2024_Lead10["Country Name"], top2024_Lead10["Leader Index"])
plt.title("Top 10 Asian country by Leader Index in 2024")
plt.xlabel("Leader Index")
plt.ylabel("Country Name")
plt.gca().invert_yaxis()
plt.savefig("../research2/graphs/Leader10(2024).png", dpi=300, bbox_inches="tight")

#Heatmap для лидеров Азии
top_countries = top2024_Lead10["Country Name"].tolist()
heatmap_data = avtub.loc[top_countries, cols].copy()

heatmap_scaled = pd.DataFrame(
    scaler.fit_transform(heatmap_data),
    index=heatmap_data.index,
    columns=heatmap_data.columns
)
plt.figure(figsize=(10,6))
sns.heatmap(
    heatmap_scaled,
    annot=True,
    cmap="YlOrRd",
    linewidths=0.5
)
plt.title("Top 10 asian leaders - Heatmap")
plt.savefig("../research2/graphs/Leader10(2024).HEATMAP.png", dpi=300, bbox_inches="tight")

#Radar стран лидеров
data_scaled = data.copy()
data_scaled[cols] = scaler.fit_transform(data[cols])
def radar(country):
    if country not in data_scaled.index:
        print("Страна не найдена:", country)
        return
    row = data_scaled.loc[country, cols]
    values = row.values.tolist()
    values += values[:1]
    angles = np.linspace(0, 2*np.pi, len(cols), endpoint=False).tolist()
    angles += angles[:1]
    plt.figure(figsize=(6,6))
    ax = plt.subplot(111, polar=True)
    ax.plot(angles, values, linewidth=2)
    ax.fill(angles, values, alpha=0.3)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(cols)
    plt.title(f"Economic Profile: {country}")
    plt.savefig(f"../research2/graphs/Radar_{country}.png", dpi=300, bbox_inches="tight")

for i in top_countries:
    radar(i)
    

#Отклонение показателей страны от мирового среднего
def deviation(country):
    world_mean = avtub[cols].mean()
    row = avtub.loc[country, cols]
    dev = row - world_mean
    plt.figure(figsize=(10,5))
    plt.bar(cols, dev)
    plt.axhline(0, color="black", linewidth=1)
    plt.title(f"Deviation from world average: {country}")
    plt.xticks(rotation=45)
    plt.ylabel("Deviation")
    plt.savefig(f"../research2/graphs/Deviation_{country}.png", dpi=300, bbox_inches="tight")

for t in top_countries:
    deviation(t)

#Зависимость индекса лидера от гос. долга
df = data.copy()
X = 1 - df["Debt stocks|"]
Y = df["Leader Index"]
plt.figure(figsize=(8, 6))
plt.scatter(X, Y)
for country in df.index:
    plt.text(
        X.loc[country],
        Y.loc[country],
        country,
        fontsize=8
    )
plt.xlabel("1 - Debt stocks(norm)")
plt.ylabel("Leader Index")
plt.title("Debt vs Leader Index")
plt.grid(True)
plt.savefig(f"../research2/graphs/Leader & Debt.png", dpi=300, bbox_inches="tight")


print(df)