# The GLP-1 Boom: interactive dashboard (Streamlit version of the Tableau dashboard)
# Run from the project folder with:  uv run streamlit run app/streamlit_app.py

from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# Brand kit (same colours and fonts as the presentation)
TEAL = "#0D7377"
DARK = "#0F292E"
CORAL = "#E05A47"
MINT = "#99F6E4"
BG = "#F3F8F7"
MUTED = "#476066"
GRID = "#CDE0DD"
GREY = "#8BBAB5"

# One colour per substance, so every chart uses the same colours
SUBSTANCE_COLORS = {
    "Tirzepatide": CORAL,
    "Semaglutide": TEAL,
    "Dulaglutide": "#5C767A",
    "Liraglutide": "#2DD4BF",
    "Exenatide": GREY,
}
INDICATION_COLORS = {
    "Diabetes and obesity": CORAL,
    "Diabetes": TEAL,
    "Unclear": GREY,
    "Obesity": "#2DD4BF",
}

# Data files (created by notebook 04_dashboard_data.ipynb)
DATA_FOLDER = Path(__file__).parent.parent / "data" / "clean"
DASHBOARD_FILE = DATA_FOLDER / "glp1_dashboard.csv"
FORECAST_FILE = DATA_FOLDER / "glp1_cost_forecast.csv"


# Page setup and styling
st.set_page_config(page_title="The GLP-1 Boom | Dashboard", layout="wide")

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=DM+Sans:wght@400;500;700&family=JetBrains+Mono:wght@500;700&display=swap');
    html, body, [class*="css"], .stMarkdown, p, label {{ font-family: 'DM Sans', sans-serif; }}
    .stApp {{ background-color: {BG}; }}
    .block-container {{ padding-top: 3.5rem; }}
    .eyebrow {{ font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; letter-spacing: 2px;
                text-transform: uppercase; color: {CORAL}; font-weight: 700; margin-bottom: 0.2rem; }}
    .title {{ font-family: 'Space Grotesk', sans-serif; font-size: 2.6rem; font-weight: 700;
              color: {DARK}; line-height: 1.1; margin: 0; }}
    .title span {{ color: {TEAL}; }}
    .subtitle {{ color: {MUTED}; font-size: 1.05rem; margin-top: 0.4rem; margin-bottom: 1.2rem; }}
    .kpi {{ background: white; border-radius: 16px; padding: 1.2rem 1.4rem;
            box-shadow: 0 2px 12px rgba(15,41,46,0.08); height: 100%; }}
    .kpi.teal {{ background: {TEAL}; }}
    .kpi.dark {{ background: {DARK}; }}
    .kpi-label {{ font-family: 'JetBrains Mono', monospace; font-size: 0.75rem; letter-spacing: 1.5px;
                  text-transform: uppercase; color: {MUTED}; }}
    .kpi-value {{ font-family: 'Space Grotesk', sans-serif; font-size: 2.4rem; font-weight: 700;
                  color: {DARK}; line-height: 1.2; }}
    .kpi-note {{ font-size: 0.85rem; color: {MUTED}; }}
    .kpi.teal .kpi-label, .kpi.teal .kpi-note {{ color: #CCFBF1; }}
    .kpi.teal .kpi-value {{ color: white; }}
    .kpi.dark .kpi-label, .kpi.dark .kpi-note {{ color: #B9CFCC; }}
    .kpi.dark .kpi-value {{ color: {CORAL}; }}
    .section {{ margin-bottom: 0.4rem; font-family: 'Space Grotesk', sans-serif; font-size: 1.25rem; font-weight: 700;
                color: {DARK}; margin: 0.6rem 0 0 0; }}
    .source {{ color: {MUTED}; font-size: 0.8rem; margin-top: 1.5rem; }}
    section[data-testid="stSidebar"] {{ background-color: {DARK}; }}
    section[data-testid="stSidebar"] * {{ color: #F3F8F7; }}
    section[data-testid="stSidebar"] [data-baseweb="select"] * {{ color: {DARK}; }}
    </style>
    """,
    unsafe_allow_html=True,
)


# Load the data (cached, so it only loads once)
@st.cache_data
def load_data():
    dashboard = pd.read_csv(DASHBOARD_FILE, parse_dates=["year_month"])
    forecast = pd.read_csv(FORECAST_FILE, parse_dates=["year_month"])
    return dashboard, forecast


df, forecast = load_data()


# Sidebar filters
st.sidebar.markdown("## Filters")

months = sorted(df["year_month"].unique())
month_labels = [pd.Timestamp(m).strftime("%b %Y") for m in months]
start_label, end_label = st.sidebar.select_slider(
    "Period", options=month_labels, value=(month_labels[0], month_labels[-1])
)
start_month = months[month_labels.index(start_label)]
end_month = months[month_labels.index(end_label)]

regions = st.sidebar.multiselect(
    "Region", sorted(df["regional_office_name"].dropna().unique()), placeholder="All regions"
)

# The ICB list only shows ICBs from the selected regions
icb_options = df if not regions else df[df["regional_office_name"].isin(regions)]
icbs = st.sidebar.multiselect(
    "ICB", sorted(icb_options["icb_name"].dropna().unique()), placeholder="All ICBs"
)
# Substance and brand limit each other:
# picking a brand shows only its substance, picking a substance shows only its brands.
# We read the current choices from st.session_state before drawing the two filters.
chosen_substances = st.session_state.get("substance_filter", [])
chosen_brands = st.session_state.get("brand_filter", [])

substance_rows = df if not chosen_brands else df[df["brand"].isin(chosen_brands)]
substance_options = set(substance_rows["bnf_chemical_substance"].dropna()) | set(chosen_substances)
substances = st.sidebar.multiselect(
    "Substance", sorted(substance_options), placeholder="All substances", key="substance_filter"
)

brand_rows = df if not substances else df[df["bnf_chemical_substance"].isin(substances)]
brand_options = set(brand_rows["brand"].dropna()) | set(chosen_brands)
brands = st.sidebar.multiselect(
    "Brand", sorted(brand_options), placeholder="All brands", key="brand_filter"
)

# Apply the filters (an empty filter means "all")
filtered = df[(df["year_month"] >= start_month) & (df["year_month"] <= end_month)]
if regions:
    filtered = filtered[filtered["regional_office_name"].isin(regions)]
if icbs:
    filtered = filtered[filtered["icb_name"].isin(icbs)]
if substances:
    filtered = filtered[filtered["bnf_chemical_substance"].isin(substances)]
if brands:
    filtered = filtered[filtered["brand"].isin(brands)]

st.sidebar.markdown("---")
st.sidebar.caption(
    "Data: NHSBSA English Prescribing Dataset, March 2025 – August 2026. "
    "Costs are list prices, before the confidential NHS discount."
)

if filtered.empty:
    st.warning("No data for this selection. Try removing some filters.")
    st.stop()


# Header
st.markdown('<div class="eyebrow">NHS England prescribing · Interactive dashboard</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="title">The GLP-1 Boom: <span>Ozempic, Wegovy</span> and <span>Mounjaro</span></div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="subtitle">How fast is the market for diabetes and obesity drugs growing, '
    "and how much does it cost the NHS?</div>",
    unsafe_allow_html=True,
)


# KPI cards
monthly = filtered.groupby("year_month", as_index=False)[["items", "actual_cost"]].sum()

total_items = monthly["items"].sum()
total_cost = monthly["actual_cost"].sum()
first_items = monthly["items"].iloc[0]
last_items = monthly["items"].iloc[-1]
growth = (last_items / first_items - 1) if first_items > 0 else 0
forecast_12m = forecast.loc[forecast["type"] == "Forecast", "actual_cost"].sum()


def format_money(value):
    if value >= 1e9:
        return f"£{value / 1e9:.2f}B"
    return f"£{value / 1e6:.1f}M"


def format_count(value):
    if value >= 1e6:
        return f"{value / 1e6:.1f}M"
    return f"{value / 1e3:.0f}K"


def kpi_card(label, value, note, style=""):
    return (
        f'<div class="kpi {style}"><div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div><div class="kpi-note">{note}</div></div>'
    )


first_label = monthly["year_month"].iloc[0].strftime("%b %Y")
last_label = monthly["year_month"].iloc[-1].strftime("%b %Y")

col1, col2, col3, col4 = st.columns(4)
col1.markdown(kpi_card("Total items", format_count(total_items), "Prescription items dispensed"), unsafe_allow_html=True)
col2.markdown(kpi_card("Total cost", format_money(total_cost), "Cost to the NHS (list price)", "teal"), unsafe_allow_html=True)
col3.markdown(
    kpi_card("Growth in monthly items", f"{growth:+.1%}", f"{first_label} → {last_label}"),
    unsafe_allow_html=True,
)
col4.markdown(
    kpi_card("Forecast · next 12 months", format_money(forecast_12m), "All of England, all GLP-1s", "dark"),
    unsafe_allow_html=True,
)


# Shared chart style
def style_chart(fig, height=380):
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="DM Sans, sans-serif", color=MUTED, size=13),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        hovermode="x unified",
    )
    fig.update_xaxes(showgrid=False, linecolor=GRID)
    fig.update_yaxes(gridcolor=GRID, zeroline=False)
    return fig


# Row 1: monthly items and cost, market share
left, right = st.columns(2)

with left:
    st.markdown('<div class="section">Monthly items and cost</div>', unsafe_allow_html=True)
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=monthly["year_month"], y=monthly["items"], name="Items (left axis)",
        line=dict(color=TEAL, width=3), hovertemplate="%{y:,.0f} items",
    ))
    fig.add_trace(go.Scatter(
        x=monthly["year_month"], y=monthly["actual_cost"], name="Cost (right axis)",
        line=dict(color=CORAL, width=3), yaxis="y2", hovertemplate="£%{y:,.0f}",
    ))
    fig.update_layout(
        yaxis=dict(title="Items", rangemode="tozero"),
        yaxis2=dict(title="Cost (£)", overlaying="y", side="right", rangemode="tozero", showgrid=False),
    )
    # Mark the Mounjaro price rise if it is inside the selected period
    price_rise = pd.Timestamp("2025-09-01")
    if start_month <= price_rise <= end_month:
        fig.add_vline(x=price_rise, line_dash="dot", line_color=DARK)
        fig.add_annotation(x=price_rise, y=1, yref="paper", text="Mounjaro price rise",
                           showarrow=False, xanchor="left", font=dict(color=DARK))
    st.plotly_chart(style_chart(fig), width="stretch")

with right:
    st.markdown('<div class="section">Market share by substance (% of items)</div>', unsafe_allow_html=True)
    share = filtered.pivot_table(index="year_month", columns="bnf_chemical_substance",
                                 values="items", aggfunc="sum").fillna(0)
    share = share.div(share.sum(axis=1), axis=0) * 100
    fig = go.Figure()
    for substance in share.columns:
        fig.add_trace(go.Scatter(
            x=share.index, y=share[substance], name=substance, stackgroup="one",
            line=dict(color=SUBSTANCE_COLORS.get(substance, GREY), width=1),
            hovertemplate="%{y:.1f}%",
        ))
    fig.update_yaxes(title="Share of items (%)", range=[0, 100])
    st.plotly_chart(style_chart(fig), width="stretch")


# Row 2: items by indication, top ICBs
left, right = st.columns(2)

with left:
    st.markdown('<div class="section">Items by indication</div>', unsafe_allow_html=True)
    by_indication = filtered.groupby(["year_month", "indication"], as_index=False)["items"].sum()
    fig = go.Figure()
    for indication in by_indication["indication"].unique():
        data = by_indication[by_indication["indication"] == indication]
        fig.add_trace(go.Scatter(
            x=data["year_month"], y=data["items"], name=indication,
            line=dict(color=INDICATION_COLORS.get(indication, GREY), width=3),
            hovertemplate="%{y:,.0f} items",
        ))
    fig.update_yaxes(title="Items", rangemode="tozero")
    st.plotly_chart(style_chart(fig), width="stretch")
    st.caption("“Diabetes and obesity” is Mounjaro, licensed for both. The data does not say why it was prescribed.")

with right:
    st.markdown('<div class="section">Top 10 ICBs by cost</div>', unsafe_allow_html=True)
    known_icbs = filtered[~filtered["icb_name"].str.contains("Unidentified", case=False, na=True)]
    top_icbs = (known_icbs.groupby("icb_name", as_index=False)["actual_cost"].sum()
                .sort_values("actual_cost", ascending=False).head(10)
                .sort_values("actual_cost"))
    fig = go.Figure(go.Bar(
        x=top_icbs["actual_cost"], y=top_icbs["icb_name"], orientation="h",
        marker_color=TEAL, hovertemplate="£%{x:,.0f}<extra></extra>",
    ))
    fig.update_xaxes(title="Cost (£)", gridcolor=GRID)
    fig.update_yaxes(gridcolor="white")
    fig = style_chart(fig)
    fig.update_layout(hovermode="closest", showlegend=False)
    st.plotly_chart(fig, width="stretch")
    st.caption("Totals, not per patient: larger ICBs rank higher.")


# Row 3: cost forecast (always all of England)
st.markdown('<div class="section">Cost forecast: next 12 months (all of England)</div>', unsafe_allow_html=True)
actual = forecast[forecast["type"] == "Actual"]
future = forecast[forecast["type"] == "Forecast"]
# Join the forecast line to the last actual month, so there is no gap
future = pd.concat([actual.tail(1), future])

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=actual["year_month"], y=actual["actual_cost"], name="Actual",
    line=dict(color=TEAL, width=3), hovertemplate="£%{y:,.0f}",
))
fig.add_trace(go.Scatter(
    x=future["year_month"], y=future["actual_cost"], name="Forecast",
    line=dict(color=CORAL, width=3, dash="dash"), hovertemplate="£%{y:,.0f}",
))
fig.update_yaxes(title="Cost per month (£)", rangemode="tozero")
st.plotly_chart(style_chart(fig, height=340), width="stretch")
st.caption(
    "Linear trend fitted on September 2025 – August 2026, after the Mounjaro price rise. "
    "Not affected by the filters. Excludes future price changes and the confidential NHS discount."
)

st.markdown(
    '<div class="source">Source: NHSBSA English Prescribing Dataset (GP prescriptions dispensed in England), '
    "March 2025 – August 2026. Catarina Braga Macedo · Data Analyst · December 2026</div>",
    unsafe_allow_html=True,
)
