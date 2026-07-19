import pandas as pd
import numpy
import statistics
import matplotlib.pyplot as plt
import seaborn as sns
import os
os.makedirs("../research1/tables", exist_ok=True)
os.makedirs("../research1/graphs", exist_ok=True)


#Экономический рост Азии!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#Как изменялась экономика азиатских стран за последние десятилетия
#и какие страны развивались быстрее остальных?


tuble1 = pd.read_csv("../data/cleaned_data.csv")

#print("Средние показатели по странам: ")
avtub = tuble1.groupby("Country Name").mean(numeric_only=True).reset_index()
avtub = avtub.drop(columns="Year")
avtub.to_csv("../research1/tables/avtub.csv", index=False)

#print("Средние показатели по годам: ")
avtubyear = tuble1.groupby("Year").mean(numeric_only=True).reset_index()
avtubyear.to_csv("../research1/tables/avtubyear.csv", index=False)

plt.figure(figsize=(10, 6))
plt.plot(avtubyear.index, avtubyear["GDP, PPP|"])
plt.title("Динамика ВВП Азии")
plt.ylabel("GDP, PPP|")
plt.xlabel(avtubyear.index)
plt.grid(True)
plt.savefig("../research1/graphs/GDP.png", dpi=300, bbox_inches="tight")

plt.figure(figsize=(10, 6))
plt.plot(avtubyear.index, avtubyear["FDI|"])
plt.title("Динамика инвестиций Азии")
plt.ylabel("FDI|")
plt.xlabel(avtubyear.index)
plt.grid(True)
plt.savefig("../research1/graphs/FDI.png", dpi=300, bbox_inches="tight")

plt.figure(figsize=(10, 6))
plt.plot(avtubyear.index, avtubyear["Exports|"])
plt.title("Динамика экспорта Азии")
plt.ylabel("Exports|")
plt.xlabel(avtubyear.index)
plt.grid(True)
plt.savefig("../research1/graphs/Exp.png", dpi=300, bbox_inches="tight")

#print("Максимум по странам: ")
maxtub = tuble1.groupby("Country Name").max(numeric_only=True).reset_index()
maxtub = maxtub.drop(columns="Year")
maxtub.to_csv("../research1/tables/maxtub.csv", index=False)

#print("Максимум по годам: ")
maxtubyear = tuble1.groupby("Year").max(numeric_only=True).reset_index()
maxtubyear.to_csv("../research1/tables/maxtubyear.csv", index=False)

#print("Минимум по странам: ")
mintub = tuble1.groupby("Country Name").min(numeric_only=True).reset_index()
mintub = mintub.drop(columns="Year")
mintub.to_csv("../research1/tables/mintub.csv", index=False)

#print("Минимум по годам: ")
mintubyear = tuble1.groupby("Year").min(numeric_only=True).reset_index()
mintubyear.to_csv("../research1/tables/mintubyear.csv", index=False)

#print("Медиана по странам: ")
medtub = tuble1.groupby("Country Name").median(numeric_only=True).reset_index()
medtub = medtub.drop(columns="Year")
medtub.to_csv("../research1/tables/medtub.csv", index=False)

#print("Медиана по годам: ")
medtubyear = tuble1.groupby("Year").median(numeric_only=True).reset_index()
medtub.to_csv("../research1/tables/medtub.csv", index=False)

#print("Самые богатые страны: ")
tuble1_2024 = tuble1[tuble1["Year"] == 2024]
topGDP = tuble1_2024.sort_values("GDP, PPP|", ascending=False)
topGDP10 = topGDP[["Country Name", "GDP, PPP|"]].head(10)
topGDP.to_csv("../research1/tables/topGDP.csv", index=False)
plt.figure(figsize=(10, 6))
plt.barh(topGDP10["Country Name"], topGDP10["GDP, PPP|"])
plt.title("Top 10 Asian country by GDP in 2024")
plt.xlabel("GDP, PPP|")
plt.ylabel("Country Name")
plt.gca().invert_yaxis()
plt.savefig("../research1/graphs/GDP_top10.png", dpi=300, bbox_inches="tight")

#print("Самые привлекательные страны для инвестиций: ")
tuble1_2024 = tuble1[tuble1["Year"] == 2024]
topFDI = tuble1_2024.sort_values("FDI|", ascending=False)
topFDI10 = topFDI[["Country Name", "FDI|"]].head(10)
topFDI.to_csv("../research1/tables/topFDI.csv", index=False)
plt.figure(figsize=(10, 6))
plt.barh(topFDI10["Country Name"], topFDI10["FDI|"])
plt.title("Top 10 Asian country by FDI in 2024")
plt.xlabel("FDI|")
plt.ylabel("Country Name")
plt.gca().invert_yaxis()
plt.savefig("../research1/graphs/FDI_top10.png", dpi=300, bbox_inches="tight")

#print("Самые экспортно-ориентированные страны: ")
tuble1_2024 = tuble1[tuble1["Year"] == 2024]
topExp = tuble1_2024.sort_values("Exports|", ascending=False)
topExp10 = topExp[["Country Name", "Exports|"]].head(10)
topExp.to_csv("../research1/tables/topExp.csv", index=False)
plt.figure(figsize=(10, 6))
plt.barh(topExp10["Country Name"], topExp10["Exports|"])
plt.title("Top 10 Asian country by Exports in 2024")
plt.xlabel("Exports|")
plt.ylabel("Country Name")
plt.gca().invert_yaxis()
plt.savefig("../research1/graphs/Exp_top10.png", dpi=300, bbox_inches="tight")

#Гистограмма для ВВП 2024
plt.figure(figsize=(10, 6))
plt.hist(tuble1_2024["GDP, PPP|"], bins=20)
plt.title("Страны по ВВП 2024(гистограмма) ")
plt.xlabel("GDP, PPP")
plt.ylabel("Number")
plt.grid(True)
plt.savefig("../research1/graphs/GDP2024(h).png", dpi=300, bbox_inches="tight")

#Boxplot для ВВП 2024
plt.figure(figsize=(8, 6))
plt.boxplot(tuble1_2024["GDP, PPP|"].dropna())
plt.title("Страны по ВВП 2024(boxplot) ")
plt.ylabel("GDP, PPP")
plt.grid(True)
plt.savefig("../research1/graphs/GDP2024(b).png", dpi=300, bbox_inches="tight")

#Корреляция и взаимосвязи
corravtub = avtub.corr(numeric_only=True)
corravtub.to_csv("../research1/tables/corravtub.csv", index=False)

plt.figure(figsize=(10, 8))
sns.heatmap(avtub.corr(numeric_only=True), annot=True, cmap="coolwarm", fmt=".2f")
plt.savefig("../research1/graphs/corr_heatmap.png", dpi=300, bbox_inches="tight")

#Самые быстрорастущие страны
growthG = tuble1[["Country Name", "Year", "GDP, PPP|"]].dropna()
firstg = growthG.sort_values("Year").groupby("Country Name").first()
lastg = growthG.sort_values("Year").groupby("Country Name").last()
grog = (lastg["GDP, PPP|"] - firstg["GDP, PPP|"]) * 100 / firstg["GDP, PPP|"]
growthGDP_table = grog.reset_index()
growthGDP_table.columns = ["Country Name", "GDP Growth (%)"]

growthF = tuble1[["Country Name", "Year", "FDI|"]].dropna()
firstf = growthF.sort_values("Year").groupby("Country Name").first()
lastf = growthF.sort_values("Year").groupby("Country Name").last()
grof = (lastf["FDI|"] - firstf["FDI|"]) * 100 / firstf["FDI|"]
growthFDI_table = grof.reset_index()
growthFDI_table.columns = ["Country Name", "FDI Growth (%)"]

growth_table = pd.merge(growthFDI_table, growthGDP_table, on="Country Name")
growth_table.to_csv("../research1/tables/growth_table.csv", index=False)

growth_table = growth_table.sort_values("GDP Growth (%)", ascending=False)
plt.figure(figsize=(10,6))
plt.barh(growth_table["Country Name"], growth_table["GDP Growth (%)"])
plt.gca().invert_yaxis()
plt.title("GDP Growth (%)")
plt.savefig("../research1/graphs/GDP_growth(%).png", dpi=300, bbox_inches="tight")

growth_table = growth_table.sort_values("FDI Growth (%)", ascending=False)
plt.figure(figsize=(10,6))
plt.barh(growth_table["Country Name"], growth_table["FDI Growth (%)"])
plt.gca().invert_yaxis()
plt.title("FDI Growth (%)")
plt.savefig("../research1/graphs/FDI_growth(%).png", dpi=300, bbox_inches="tight")

