import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns



st.set_page_config(
    page_title="Solar Dataset Comparison Dashboard",
    layout="wide",
)

# 1. App Title and Description
st.title("Solar Energy Data: Cross-Country Comparison")
st.markdown("""
Explore solar irradiance (GHI, DNI, DHI) across Benin, Sierra Leone, and Togo. Use the sidebar to filter and explore interactive charts and tables.
""")

# 2. Data Loaders (using relative paths)
@st.cache_data
def load_data():
    benin = pd.read_csv("notebooks/data/benin_clean.csv")
    sierra = pd.read_csv("notebooks/data/sierraleone_clean.csv")
    togo = pd.read_csv("notebooks/data/togo_clean.csv")

    benin["Country"] = "Benin"
    sierra["Country"] = "Sierra Leone"
    togo["Country"] = "Togo"
    return pd.concat([benin, sierra, togo], ignore_index=True)

df = load_data()

# 3. Sidebar Filters
country_options = st.sidebar.multiselect(
    'Countries', options=df['Country'].unique(), default=df['Country'].unique()
)
metric_options = ["GHI", "DNI", "DHI"]
metric = st.sidebar.selectbox('Metric', metric_options)
date_col = st.sidebar.selectbox(
    'Select date/time column', options=[col for col in df.columns if df[col].dtype == 'object' or pd.api.types.is_datetime64_any_dtype(df[col])],
    index=0
)
df_filtered = df[df['Country'].isin(country_options)]

# 4. Boxplot: Distribution by Country
st.subheader(f"{metric} Distribution by Country")
fig1, ax1 = plt.subplots(figsize=(7,4))
sns.boxplot(data=df_filtered, x='Country', y=metric, ax=ax1)
ax1.set_ylabel(f"{metric} (W/m²)")
st.pyplot(fig1)

# 5. Compare Summary Stats Table
st.subheader("Summary Statistics Table")
sum_stats = df_filtered.groupby("Country")[metric].agg(['mean', 'median', 'std']).round(2)
st.dataframe(sum_stats, use_container_width=True)

# 6. Bar Chart: KPIs (e.g., mean GHI)
st.subheader("Country Ranking by Average {0}".format(metric))
bar_data = sum_stats['mean'].sort_values(ascending=False)
st.bar_chart(bar_data)


