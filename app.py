
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import re
from pathlib import Path

# ==========================================
# NEXUS | SUPPLY CHAIN INTELLIGENCE
# ==========================================

st.set_page_config(
    page_title="NEXUS | Analytics",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# ADVANCED DARK NAVY + GOLD THEME
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #080e1b;
    color: #edf2fa;
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1600px;
    padding: 2rem 2.2rem;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#111f35,#091321);
    border-right: 1px solid #344963;
}

section[data-testid="stSidebar"] > div {
    padding: 25px 18px;
}

h1, h2, h3, h4, p, label {
    color: #edf2fa !important;
}

h1 {
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    font-weight: 700 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg,#1c304c,#101c2e);
    border: 1px solid #344963;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 8px 25px rgba(0,0,0,.15);
}

[data-testid="stMetricLabel"] {
    color: #aabbd1 !important;
    font-size: 12px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    color: #edc36a !important;
    font-weight: 800 !important;
}

[data-testid="stMetricDelta"] {
    color: #78d6ae !important;
}

section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #182940 !important;
    border: 1px solid #3a526e !important;
    border-radius: 10px !important;
}

section[data-testid="stSidebar"] [data-baseweb="tag"] {
    background: #edc36a !important;
    border-radius: 6px !important;
}

section[data-testid="stSidebar"] [data-baseweb="tag"] span {
    color: #101827 !important;
    font-weight: 700 !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #edc36a !important;
}

.stButton button,
.stDownloadButton button {
    background: linear-gradient(135deg,#edc36a,#c99b43);
    color: #101827 !important;
    border: none;
    border-radius: 10px;
    font-weight: 800;
    min-height: 42px;
    transition: .2s;
}

.stButton button:hover,
.stDownloadButton button:hover {
    box-shadow: 0 5px 18px rgba(237,195,106,.25);
    transform: translateY(-2px);
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    border-bottom: 1px solid #344963;
}

.stTabs [data-baseweb="tab"] {
    background: #13243a;
    border-radius: 9px 9px 0 0;
    padding: 12px 15px;
}

.stTabs [aria-selected="true"] {
    color: #edc36a !important;
    border-bottom: 2px solid #edc36a !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #344963;
    border-radius: 12px;
}

[data-testid="stExpander"] {
    background: #13243a;
    border: 1px solid #344963;
    border-radius: 12px;
}

hr {
    border-color: #344963;
}

.nexus-brand {
    font-size: 25px;
    font-weight: 800;
    letter-spacing: 4px;
    color: #edc36a;
}

.nexus-subtitle {
    color: #92a6c0;
    font-size: 11px;
    letter-spacing: 3px;
}

.hero {
    background: linear-gradient(110deg,#1b304d,#101b2c);
    border: 1px solid #3a506d;
    border-radius: 18px;
    padding: 25px;
    margin-bottom: 22px;
}

.hero-small {
    color: #edc36a;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
}

.insight-card {
    background: #15263c;
    border: 1px solid #354b67;
    border-radius: 13px;
    padding: 17px;
    margin: 7px 0;
}

.insight-card b {
    color: #edc36a;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# DATA LOADING
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "supply_chain_orders.csv"


@st.cache_data
def load_data():

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "Dataset missing: data/supply_chain_orders.csv"
        )

    try:
        data = pd.read_csv(
            DATA_FILE,
            sep=None,
            engine="python",
            encoding="utf-8-sig"
        )
    except Exception:
        data = pd.read_csv(DATA_FILE, encoding="latin1")

    def clean_name(name):
        name = str(name).strip()
        name = re.sub(
            r"([a-z0-9])([A-Z])",
            r"\1_\2",
            name
        )
        name = re.sub(
            r"[^a-zA-Z0-9]+",
            "_",
            name
        )
        return name.strip("_").lower()

    data.columns = [clean_name(c) for c in data.columns]

    aliases = {
        "orderid": "order_id",
        "id": "order_id",
        "orderdate": "order_date",
        "date": "order_date",
        "region_name": "region",
        "product_category": "category",
        "product_name": "product",
        "supplier_name": "supplier",
        "shipping_carrier": "carrier",
        "qty": "quantity",
        "unitprice": "unit_price",
        "total_revenue": "revenue",
        "sales": "revenue",
        "shippingcost": "shipping_cost",
        "deliverydays": "delivery_days",
        "promiseddays": "promised_days",
        "status": "order_status"
    }

    data = data.rename(columns=aliases)

    # Required columns
    defaults = {
        "order_id": None,
        "order_date": None,
        "region": "Unknown",
        "category": "General",
        "product": "Product",
        "supplier": "Unknown",
        "carrier": "Unknown",
        "quantity": 1,
        "unit_price": 100,
        "revenue": None,
        "profit": None,
        "shipping_cost": 0,
        "delivery_days": 5,
        "promised_days": 7,
        "order_status": "Delivered",
        "customer_segment": "Consumer"
    }

    for col, default in defaults.items():

        if col not in data.columns:

            if col == "order_id":
                data[col] = [
                    f"ORD-{i+1}" for i in range(len(data))
                ]

            elif col == "order_date":
                data[col] = pd.date_range(
                    "2025-01-01",
                    periods=len(data),
                    freq="D"
                )

            elif col == "revenue":
                qty = pd.to_numeric(
                    data["quantity"], errors="coerce"
                ).fillna(0)

                price = pd.to_numeric(
                    data["unit_price"], errors="coerce"
                ).fillna(0)

                data[col] = qty * price

            elif col == "profit":
                data[col] = (
                    pd.to_numeric(
                        data["revenue"], errors="coerce"
                    ).fillna(0) * .20
                )

            else:
                data[col] = default

    # Dates
    data["order_date"] = pd.to_datetime(
        data["order_date"], errors="coerce"
    )

    if data["order_date"].isna().all():
        data["order_date"] = pd.date_range(
            "2025-01-01",
            periods=len(data),
            freq="D"
        )
    else:
        missing = data["order_date"].isna()
        fallback = pd.date_range(
            "2025-01-01",
            periods=len(data),
            freq="D"
        )
        data.loc[missing, "order_date"] = fallback[missing]

    # Numeric data
    numeric_cols = [
        "quantity", "unit_price", "revenue",
        "profit", "shipping_cost",
        "delivery_days", "promised_days"
    ]

    for col in numeric_cols:
        data[col] = pd.to_numeric(
            data[col], errors="coerce"
        ).fillna(0)

    # Text data
    text_cols = [
        "order_id", "region", "category",
        "product", "supplier", "carrier",
        "order_status", "customer_segment"
    ]

    for col in text_cols:
        data[col] = (
            data[col].fillna("Unknown").astype(str).str.strip()
        )

    # Standard display names
    data = data.rename(columns={
        "order_id": "Order_ID",
        "order_date": "Order_Date",
        "region": "Region",
        "category": "Category",
        "product": "Product",
        "supplier": "Supplier",
        "carrier": "Carrier",
        "quantity": "Quantity",
        "unit_price": "Unit_Price",
        "revenue": "Revenue",
        "profit": "Profit",
        "shipping_cost": "Shipping_Cost",
        "delivery_days": "Delivery_Days",
        "promised_days": "Promised_Days",
        "order_status": "Order_Status",
        "customer_segment": "Customer_Segment"
    })

    return data


try:
    df = load_data()

except Exception as error:
    st.error("Dataset Loading Error")
    st.exception(error)
    st.stop()


# ==========================================
# SIDEBAR BRAND
# ==========================================

with st.sidebar:

    st.markdown(
        """
        <div class="nexus-brand">◈ NEXUS</div>
        <div class="nexus-subtitle">
        INTELLIGENCE CONTROL CENTER
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### ◈ DATA FILTERS")
    st.caption("Customize your analytics view")

    with st.expander("LOCATION FILTERS", expanded=True):

        region_options = sorted(df["Region"].unique())

        regions = st.multiselect(
            "Business Region",
            region_options,
            default=region_options
        )

    with st.expander("PRODUCT FILTERS", expanded=True):

        category_options = sorted(df["Category"].unique())

        categories = st.multiselect(
            "Product Category",
            category_options,
            default=category_options
        )

    with st.expander("DELIVERY FILTERS", expanded=True):

        status_options = sorted(df["Order_Status"].unique())

        statuses = st.multiselect(
            "Order Status",
            status_options,
            default=status_options
        )

        carrier_options = sorted(df["Carrier"].unique())

        carriers = st.multiselect(
            "Shipping Carrier",
            carrier_options,
            default=carrier_options
        )

    st.divider()

    st.markdown("### ◷ DATE RANGE")

    start_default = df["Order_Date"].min().date()
    end_default = df["Order_Date"].max().date()

    date_range = st.date_input(
        "Select Period",
        value=(start_default, end_default),
        min_value=start_default,
        max_value=end_default
    )

    st.divider()

    st.markdown("### ◈ DATASET STATUS")

    st.markdown(
        f"""
        <div class="insight-card">
        <b>DATA CONNECTED</b><br>
        Records: {len(df):,}<br>
        Regions: {df['Region'].nunique()}<br>
        Products: {df['Product'].nunique()}<br>
        Suppliers: {df['Supplier'].nunique()}
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# FILTER ENGINE
# ==========================================

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = start_default, end_default

filtered = df[
    df["Region"].isin(regions)
    & df["Category"].isin(categories)
    & df["Order_Status"].isin(statuses)
    & df["Carrier"].isin(carriers)
    & (df["Order_Date"].dt.date >= start_date)
    & (df["Order_Date"].dt.date <= end_date)
].copy()

if filtered.empty:
    st.warning("No matching data. Please change your filters.")
    st.stop()


# ==========================================
# KPI CALCULATIONS
# ==========================================

total_revenue = filtered["Revenue"].sum()
total_orders = len(filtered)
total_profit = filtered["Profit"].sum()
total_shipping = filtered["Shipping_Cost"].sum()
total_quantity = filtered["Quantity"].sum()

avg_order = (
    total_revenue / total_orders
    if total_orders else 0
)

avg_delivery = filtered["Delivery_Days"].mean()

on_time = (
    filtered["Delivery_Days"]
    <= filtered["Promised_Days"]
).mean() * 100

delayed = (
    filtered["Delivery_Days"]
    > filtered["Promised_Days"]
).sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue else 0
)


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-small">
        NEXUS / BUSINESS INTELLIGENCE
        </div>
        <h1>Supply Chain Command Center</h1>
        <p style="color:#9fb2cc !important">
        Monitor business performance, logistics operations,
        product intelligence and financial analytics.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# KPI DASHBOARD
# ==========================================

st.markdown("### EXECUTIVE OVERVIEW")

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric(
    "TOTAL REVENUE",
    f"₹{total_revenue:,.0f}"
)

k2.metric(
    "TOTAL ORDERS",
    f"{total_orders:,}"
)

k3.metric(
    "AVERAGE ORDER",
    f"₹{avg_order:,.0f}"
)

k4.metric(
    "ON-TIME DELIVERY",
    f"{on_time:.1f}%"
)

k5.metric(
    "AVG DELIVERY",
    f"{avg_delivery:.1f} Days"
)

st.divider()


# ==========================================
# TABS
# ==========================================

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "◈ Executive",
    "◉ Logistics",
    "▦ Products",
    "₹ Finance",
    "⌕ Orders",
    "✦ Insights"
])


# ==========================================
# EXECUTIVE TAB
# ==========================================

with tab1:

    st.markdown("### Revenue Intelligence")

    left, right = st.columns([1.6, 1])

    with left:

        monthly = (
            filtered.set_index("Order_Date")
            .resample("MS")["Revenue"]
            .sum()
            .reset_index()
        )

        fig = px.area(
            monthly,
            x="Order_Date",
            y="Revenue",
            title="Monthly Revenue Trend",
            template="plotly_dark"
        )

        fig.update_traces(
            line_color="#edc36a",
            fillcolor="rgba(237,195,106,0.16)"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#edf2fa"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        region_data = (
            filtered.groupby("Region", as_index=False)["Revenue"]
            .sum()
        )

        fig = px.pie(
            region_data,
            names="Region",
            values="Revenue",
            hole=.65,
            title="Revenue by Region",
            template="plotly_dark"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#edf2fa"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Order Status Distribution")

    status_data = (
        filtered["Order_Status"]
        .value_counts()
        .rename_axis("Status")
        .reset_index(name="Orders")
    )

    fig = px.bar(
        status_data,
        x="Status",
        y="Orders",
        color="Status",
        template="plotly_dark",
        title="Order Status Analysis"
    )

    st.plotly_chart(fig, use_container_width=True)


# ==========================================
# LOGISTICS TAB
# ==========================================

with tab2:

    st.markdown("### Logistics Performance")

    a, b = st.columns(2)

    with a:

        fig = px.box(
            filtered,
            x="Carrier",
            y="Delivery_Days",
            color="Carrier",
            title="Delivery Days by Carrier",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

    with b:

        supplier_data = (
            filtered.groupby("Supplier", as_index=False)["Revenue"]
            .sum()
            .sort_values("Revenue")
        )

        fig = px.bar(
            supplier_data,
            x="Revenue",
            y="Supplier",
            orientation="h",
            title="Supplier Revenue Ranking",
            template="plotly_dark",
            color_discrete_sequence=["#edc36a"]
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Carrier Performance")

    carrier_data = (
        filtered.groupby("Carrier")
        .agg(
            Orders=("Order_ID", "count"),
            Average_Delivery=("Delivery_Days", "mean"),
            Shipping_Cost=("Shipping_Cost", "sum")
        )
        .reset_index()
    )

    st.dataframe(
        carrier_data,
        use_container_width=True,
        hide_index=True
    )

    st.metric("Delayed Orders", f"{delayed:,}")


# ==========================================
# PRODUCT TAB
# ==========================================

with tab3:

    st.markdown("### Product Intelligence")

    a, b = st.columns(2)

    with a:

        category_data = (
            filtered.groupby("Category", as_index=False)["Revenue"]
            .sum()
        )

        fig = px.bar(
            category_data,
            x="Category",
            y="Revenue",
            color="Category",
            title="Category Revenue",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

    with b:

        fig = px.scatter(
            filtered,
            x="Quantity",
            y="Revenue",
            color="Category",
            hover_data=["Product", "Order_ID"],
            title="Quantity vs Revenue",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

    product_data = (
        filtered.groupby("Product")
        .agg(
            Total_Quantity=("Quantity", "sum"),
            Total_Revenue=("Revenue", "sum"),
            Total_Orders=("Order_ID", "count")
        )
        .reset_index()
        .sort_values("Total_Revenue", ascending=False)
    )

    st.markdown("### Product Performance Table")

    st.dataframe(
        product_data,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# FINANCE TAB
# ==========================================

with tab4:

    st.markdown("### Financial Intelligence")

    a, b, c = st.columns(3)

    a.metric("TOTAL REVENUE", f"₹{total_revenue:,.0f}")
    b.metric("ESTIMATED PROFIT", f"₹{total_profit:,.0f}")
    c.metric("SHIPPING COST", f"₹{total_shipping:,.0f}")

    st.metric("ESTIMATED PROFIT MARGIN", f"{profit_margin:.2f}%")

    financial = (
        filtered.groupby("Category", as_index=False)
        [["Revenue", "Profit", "Shipping_Cost"]]
        .sum()
    )

    fig = px.bar(
        financial,
        x="Category",
        y=["Revenue", "Profit", "Shipping_Cost"],
        barmode="group",
        title="Financial Performance by Category",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Profit is estimated at 20% when actual cost data is unavailable."
    )


# ==========================================
# ORDER EXPLORER TAB
# ==========================================

with tab5:

    st.markdown("### Order Management Explorer")

    search = st.text_input(
        "Search Order ID, Product, Supplier or Carrier",
        placeholder="Type your search..."
    )

    order_result = filtered.copy()

    if search:
        mask = order_result.astype(str).apply(
            lambda col: col.str.contains(
                search,
                case=False,
                na=False
            )
        ).any(axis=1)

        order_result = order_result[mask]

    st.caption(f"{len(order_result):,} matching orders")

    st.dataframe(
        order_result.sort_values(
            "Order_Date",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "DOWNLOAD FILTERED ORDERS",
        data=order_result.to_csv(index=False).encode("utf-8"),
        file_name="NEXUS_Filtered_Orders.csv",
        mime="text/csv"
    )


# ==========================================
# BUSINESS INSIGHTS TAB
# ==========================================

with tab6:

    st.markdown("### Automated Business Insights")

    best_region = (
        filtered.groupby("Region")["Revenue"]
        .sum().idxmax()
    )

    best_category = (
        filtered.groupby("Category")["Revenue"]
        .sum().idxmax()
    )

    slowest_carrier = (
        filtered.groupby("Carrier")["Delivery_Days"]
        .mean().idxmax()
    )

    best_supplier = (
        filtered.groupby("Supplier")["Revenue"]
        .sum().idxmax()
    )

    insights = [
        ("TOP REGION", best_region),
        ("TOP PRODUCT CATEGORY", best_category),
        ("TOP SUPPLIER", best_supplier),
        ("SLOWEST CARRIER", slowest_carrier),
        ("DELAYED ORDERS", f"{delayed:,}"),
        ("TOTAL QUANTITY", f"{total_quantity:,.0f}")
    ]

    for i in range(0, len(insights), 2):

        a, b = st.columns(2)

        for col, item in zip(
            [a, b],
            insights[i:i+2]
        ):

            with col:

                st.markdown(
                    f"""
                    <div class="insight-card">
                        <div style="color:#91a6c1;font-size:11px;
                        letter-spacing:2px">{item[0]}</div>
                        <h3 style="color:#edc36a;margin-top:8px">
                        {item[1]}
                        </h3>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.divider()

    st.markdown("### Operational Summary")

    st.write(f"Total Revenue: ₹{total_revenue:,.2f}")
    st.write(f"Average Delivery: {avg_delivery:.2f} days")
    st.write(f"On-Time Delivery: {on_time:.2f}%")
    st.write(f"Estimated Profit: ₹{total_profit:,.2f}")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="text-align:center;padding:25px;color:#8295ae">
    <div style="font-size:23px;font-weight:800;
    color:#edc36a;letter-spacing:4px">
    ◈ NEXUS ANALYTICS
    </div>
    SUPPLY CHAIN & LOGISTICS INTELLIGENCE
    <br><br>
    Advanced Analytics Portfolio Project
    <br>
    Synthetic / Sample Dataset
</div>
""", unsafe_allow_html=True)
