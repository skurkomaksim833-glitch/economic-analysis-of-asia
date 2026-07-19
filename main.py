import pandas as pd
import numpy
import statistics
import matplotlib.pyplot as plt
import seaborn as sns
asian_countries = [
    "China",
    "Japan",
    "Korea, Rep.",
    "Singapore",
    "Hong Kong SAR, China",
    "Macao SAR, China",
    "Taiwan, China",
    "Viet Nam",
    "Thailand",
    "Malaysia",
    "Indonesia",
    "Philippines",
    "Cambodia",
    "Lao PDR",
    "Myanmar",
    "Brunei Darussalam",
    "Mongolia",
    "India",
    "Pakistan",
    "Bangladesh",
    "Sri Lanka",
    "Nepal",
    "Bhutan",
    "Maldives"
]


data1 = pd.read_csv("data/Foreign direct investment.csv")
data1 = data1.drop(columns=["Country Code", "Indicator Name", "Indicator Code", "1960", "1961", "1962", "1963", "1964", "1965", "1966", "1967", "1968", "1969", "2025"])
long_data1 = data1.melt(
    id_vars="Country Name",
    var_name="Year",
    value_name="FDI|"
)
asia1 = long_data1[long_data1["Country Name"].isin(asian_countries)]

data2 = pd.read_csv("data/GDP per capita, PPP.csv")
data2 = data2.drop(columns=["Country Code", "Indicator Name", "Indicator Code", "1960", "1961", "1962", "1963", "1964", "1965", "1966", "1967", "1968", "1969", "1970", "1971", "1972", "1973", "1974", "1975", "1976", "1977", "1978", "1979", "1980", "1981", "1982", "1983", "1984", "1985", "1986", "1987", "1988", "1989", "2025"])
long_data2 = data2.melt(
    id_vars="Country Name",
    var_name="Year",
    value_name="GDP, PPP|"
)
asia2 = long_data2[long_data2["Country Name"].isin(asian_countries)]

data3 = pd.read_csv("data/GDP per capita growth.csv")
data3 = data3.drop(columns=["Country Code", "Indicator Name", "Indicator Code", "1960", "2025"])
long_data3 = data3.melt(
    id_vars="Country Name",
    var_name="Year",
    value_name="GDP, %|"
)
asia3 = long_data3[long_data3["Country Name"].isin(asian_countries)]

data4 = pd.read_csv("data/Exports of goods and services.csv")
data4 = data4.drop(columns=["Country Code", "Indicator Name", "Indicator Code", "2025"])
long_data4 = data4.melt(
    id_vars="Country Name",
    var_name="Year",
    value_name="Exports|"
)
asia4 = long_data4[long_data4["Country Name"].isin(asian_countries)]

data5 = pd.read_csv("data/Expense.csv")
data5 = data5.drop(columns=["Country Code", "Indicator Name", "Indicator Code", "1960", "1961", "1962", "1963", "1964", "1965", "1966", "1967", "1968", "1969", "1970", "1971", "2025"])
long_data5 = data5.melt(
    id_vars="Country Name",
    var_name="Year",
    value_name="Expense|"
)
asia5 = long_data5[long_data5["Country Name"].isin(asian_countries)]

data6 = pd.read_csv("data/Central government debt.csv")
data6 = data6.drop(columns=["Country Code", "Indicator Name", "Indicator Code", "1960", "1961", "1962", "1963", "1964", "1965", "1966", "1967", "1968", "1969", "1970", "1971", "1972", "1973", "1974", "1975", "1976", "1977", "1978", "1979", "1980", "1981", "1982", "1983", "1984", "1985", "1986", "1987", "1988", "1989", "2025"])
long_data6 = data6.melt(
    id_vars="Country Name",
    var_name="Year",
    value_name="Gov debt|"
)
asia6 = long_data6[long_data6["Country Name"].isin(asian_countries)]

data7 = pd.read_csv("data/Real interest rate.csv")
data7 = data7.drop(columns=["Country Code", "Indicator Name", "Indicator Code", "1960", "2025"])
long_data7 = data7.melt(
    id_vars="Country Name",
    var_name="Year",
    value_name="Interest rate|"
)
asia7 = long_data7[long_data7["Country Name"].isin(asian_countries)]

data8 = pd.read_csv("data/Total reserves.csv")
data8 = data8.drop(columns=["Country Code", "Indicator Name", "Indicator Code", "2025"])
long_data8 = data8.melt(
    id_vars="Country Name",
    var_name="Year",
    value_name="Reserves|"
)
asia8 = long_data8[long_data8["Country Name"].isin(asian_countries)]

data9 = pd.read_csv("data/Debt stocks.csv")
data9 = data9.drop(columns=["Country Code", "Indicator Name", "Indicator Code", "1960", "1961", "1962", "1963", "1964", "1965", "1966", "1967", "1968", "1969", "2025"])
long_data9 = data9.melt(
    id_vars="Country Name",
    var_name="Year",
    value_name="Debt stocks|"
)
asia9 = long_data9[long_data9["Country Name"].isin(asian_countries)]


table = pd.merge(
    asia1,
    asia2,
    on=["Year", "Country Name"],
    how="outer"
)
table1 = pd.merge(
    table,
    asia3,
    on=["Year", "Country Name"],
    how="outer"
)
table2 = pd.merge(
    table1,
    asia4,
    on=["Year", "Country Name"],
    how="outer"
)
table3 = pd.merge(
    table2,
    asia5,
    on=["Year", "Country Name"],
    how="outer"
)
table4 = pd.merge(
    table3,
    asia6,
    on=["Year", "Country Name"],
    how="outer"
)
table5 = pd.merge(
    table4,
    asia7,
    on=["Year", "Country Name"],
    how="outer"
)
table6 = pd.merge(
    table5,
    asia8,
    on=["Year", "Country Name"],
    how="outer"
)
table_all = pd.merge(
    table6,
    asia9,
    on=["Year", "Country Name"],
    how="outer"
)

table_all = table_all[table_all["Year"] != "Unnamed: 70"]
table_all["Year"] = table_all["Year"].astype(int)

table_all.to_csv("data/cleaned_data.csv", index=False)


