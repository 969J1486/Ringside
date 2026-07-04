import streamlit as st
import pandas as pd
from datetime import date

# --------------------------------------------------
# PAGE SETUP
# --------------------------------------------------

st.set_page_config(
    page_title="Ringside",
    page_icon="🐂",
    layout="centered"
)

st.image("ringside_logo.png", width=230)

# --------------------------------------------------
# MOBILE-FIRST CSS
# --------------------------------------------------

st.markdown(
    """
    <style>
    html, body, [data-testid="stAppViewContainer"] {
        overflow-x: hidden !important;
    }

.block-container {
    padding-top: 0rem !important;
    padding-left: .55rem !important;
    padding-right: .55rem !important;
    padding-bottom: 0rem !important;
    max-width: 100% !important;
}

[data-testid="stAppViewContainer"] > .main {
    padding-top: 0rem !important;
}

main .block-container {
    padding-top: 0rem !important;
}

header[data-testid="stHeader"] {
    height: 0rem !important;
}

div[data-testid="stToolbar"] {
    display: none !important;
}

section.main > div {
    padding-top: 0rem !important;
}

div[data-testid="stAppViewContainer"] {
    padding-top: 0rem !important;
}

div[data-testid="stMainBlockContainer"] {
    padding-top: 0rem !important;
}

    h1 {
        font-size: 1.55rem !important;
        margin-top: .1rem !important;
        margin-bottom: .15rem !important;
    }

    h2, h3 {
        margin-top: .2rem !important;
        margin-bottom: .2rem !important;
    }

    hr {
        margin-top: .25rem !important;
        margin-bottom: .25rem !important;
    }

    label {
        font-size: .78rem !important;
        margin-bottom: .05rem !important;
    }

    input {
        min-height: 2.35rem !important;
        font-size: 1rem !important;
    }

    div[data-testid="stVerticalBlock"] {
        gap: .22rem !important;
    }

div[data-testid="stHorizontalBlock"] {
    gap: .35rem !important;
    flex-wrap: nowrap !important;
}

div[data-testid="stHorizontalBlock"] > div {
    min-width: 0 !important;
    flex: 1 1 0 !important;
}

    div[data-testid="column"] {
        min-width: 0 !important;
    }

    div[data-testid="stMetric"] {
        border: 1px solid rgba(160,160,160,.30);
        border-radius: 10px;
        padding: .25rem .3rem;
        min-width: 0;
    }

    div[data-testid="stMetricLabel"] {
        font-size: .66rem !important;
        white-space: nowrap;
    }

    div[data-testid="stMetricValue"] {
        font-size: .95rem !important;
        white-space: nowrap;
    }

    div[data-testid="stButton"] button {
        height: 2.6rem !important;
        font-size: 1.05rem !important;
        font-weight: 850 !important;
        border-radius: 10px !important;
        padding: .2rem .3rem !important;
    }

    div[data-testid="stButton"]:has(button[kind="primary"]) button {
        background-color: #16a34a !important;
        color: white !important;
        border: 1px solid #15803d !important;
        height: 3.0rem !important;
        font-size: 1.25rem !important;
    }

div[data-testid="stButton"]:has(button[kind="secondary"]) button {
    background-color: #b5121b !important;
    color: white !important;
    border: 1px solid #8f0e15 !important;
    height: 3.0rem !important;
    font-size: 1.25rem !important;
}
div[data-testid="stButton"]:has(button[kind="tertiary"]) button {
    background-color: #4b5563 !important;
    color: white !important;
    border: 1px solid #374151 !important;
    height: 3.0rem !important;
    font-size: 1.25rem !important;
}
    .small-title {
        font-size: .74rem;
        font-weight: 900;
        opacity: .75;
        margin-top: .1rem;
        margin-bottom: .20rem;
        text-transform: uppercase;
        letter-spacing: .04rem;
        border-top: 1px solid rgba(160,160,160,.35);
        padding-top: .22rem;
    }

    .top-card {
        border: 1px solid rgba(160,160,160,.30);
        border-radius: 10px;
        padding: .25rem .3rem;
        min-width: 0;
    }

    .top-label {
        font-size: .63rem;
        opacity: .72;
        font-weight: 850;
        white-space: nowrap;
    }

    .top-value {
        font-size: .92rem;
        font-weight: 900;
        line-height: 1.1;
        white-space: nowrap;
    }

    .bid-display {
        border: 1px solid rgba(160,160,160,.35);
        border-radius: 12px;
        padding: .3rem;
        margin-top: .1rem;
        margin-bottom: .1rem;
        text-align: center;
    }

    .bid-label {
        font-size: .66rem;
        opacity: .75;
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: .04rem;
    }

    .bid-value {
        font-size: 1.9rem;
        font-weight: 950;
        line-height: 1.0;
    }

    .hero-card {
        border: 2px solid rgba(160,160,160,.35);
        border-radius: 14px;
        padding: .5rem;
        text-align: center;
        margin-top: .25rem;
        margin-bottom: .25rem;
    }

    .hero-label {
        font-size: .75rem;
        opacity: .75;
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: .04rem;
    }

    .hero-value {
        font-size: 2.05rem;
        font-weight: 950;
        line-height: 1.05;
    }

.metric-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: .45rem;
    margin-top: .55rem;
    margin-bottom: .75rem;
}

.metric-card {
    border: 1px solid rgba(160,160,160,.35);
    border-radius: 12px;
    padding: .45rem;
    text-align: center;
    background: white;
}

.metric-label {
    font-size: .68rem;
    opacity: .75;
    font-weight: 900;
    text-transform: uppercase;
    letter-spacing: .04rem;
    margin-bottom: .15rem;
}

.metric-value {
    font-size: 1.55rem;
    line-height: 1.1;
    font-weight: 900;
    white-space: nowrap;
}
    .purchase-card {
        border: 1px solid rgba(160,160,160,.35);
        border-radius: 12px;
        padding: .5rem;
        margin-bottom: .45rem;
    }

    .purchase-title {
        font-size: 1.05rem;
        font-weight: 900;
    }

    .purchase-line {
        font-size: .88rem;
        opacity: .9;
        line-height: 1.35;
    }

    .purchase-profit {
        font-size: .95rem;
        font-weight: 900;
        line-height: 1.35;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

defaults = {
    "purchases": [],
    "lot_number": "",
    "head_count": 0,
    "purchase_weight": 0,
    "bid_price": None,
    "sex": "Steer",
    "risk": "Medium",
    "flesh": "Average",
    "lot_reset": 0,
    "bid_reset": 0,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def reset_lot():
    st.session_state.lot_reset += 1
    st.session_state.bid_reset += 1


def cycle_value(key, options):
    current = st.session_state[key]
    index = options.index(current)
    st.session_state[key] = options[(index + 1) % len(options)]


def change_bid(amount):
    current = st.session_state.get("bid_price", 0) or 0
    st.session_state.bid_price = max(current + amount, 0)


# --------------------------------------------------
# TITLE
# --------------------------------------------------



# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

with st.expander("Settings / Assumptions", expanded=False):
    purchase_date = st.date_input("Purchase date", value=date.today())

    st.subheader("Market")
    sale_price = st.number_input(
        "Expected sale price, $/cwt",
        min_value=0.00,
        value=185.00,
        step=1.00
    )

    sale_weight = st.number_input(
        "Expected sale weight, lb",
        min_value=0,
        value=1500,
        step=50
    )

    st.subheader("Costs")
    cost_of_gain = st.number_input(
        "Cost of gain, $/cwt gain",
        min_value=0.00,
        value=95.00,
        step=1.00
    )

    yardage_per_day = st.number_input(
        "Yardage per day",
        min_value=0.00,
        value=0.50,
        step=0.05
    )

    freight = st.number_input(
        "Freight per head",
        min_value=0.00,
        value=35.00,
        step=5.00
    )

    vet_cost = st.number_input(
        "Veterinary cost per head",
        min_value=0.00,
        value=35.00,
        step=5.00
    )

    lrp_cost = st.number_input(
        "LRP / Hedge cost per head",
        min_value=0.00,
        value=0.00,
        step=1.00
    )

    interest_rate = st.number_input(
        "Interest rate %",
        min_value=0.00,
        value=8.5,
        step=0.25
    )



# --------------------------------------------------
# CATTLE OFFERED
# --------------------------------------------------


lot_col, head_col, weight_col = st.columns([1.1, 1, 1.2])

with lot_col:
    lot_number = st.text_input(
        "Lot",
        key=f"lot_number_{st.session_state.lot_reset}"
    )

with head_col:
    head_count = st.number_input(
        "Head",
        min_value=0,
        step=1,
        key=f"head_count_{st.session_state.lot_reset}"
    )

with weight_col:
    purchase_weight = st.number_input(
        "Weight",
        min_value=0,
        step=25,
        key=f"purchase_weight_{st.session_state.lot_reset}"
    )

sex_col, risk_col, flesh_col = st.columns(3)

with sex_col:
    if st.button(st.session_state.sex.upper(), key="sex_button", width="stretch"):
        cycle_value("sex", ["Steer", "Heifer"])
        st.rerun()

with risk_col:
    if st.button(st.session_state.risk.upper(), key="risk_button", width="stretch"):
        cycle_value("risk", ["Low", "Medium", "High"])
        st.rerun()

with flesh_col:
    if st.button(st.session_state.flesh.upper(), key="flesh_button", width="stretch"):
        cycle_value("flesh", ["Green", "Average", "Fleshy"])
        st.rerun()

sex = st.session_state.sex
risk = st.session_state.risk
flesh = st.session_state.flesh

safe_head_count = head_count or 0
safe_purchase_weight = purchase_weight or 0

# --------------------------------------------------
# CALCULATIONS
# --------------------------------------------------

if safe_purchase_weight > 0:
    adg = 3.4 if sex == "Steer" else 3.0

    risk_costs = {
        "Low": -25,
        "Medium": 0,
        "High": 50
    }

    flesh_shrink = {
        "Green": -0.02,
        "Average": 0.00,
        "Fleshy": 0.06
    }

    risk_cost = risk_costs[risk]
    shrink_pct = flesh_shrink[flesh]

    adjusted_purchase_weight = safe_purchase_weight * (1 - shrink_pct)
    gain_needed = max(sale_weight - adjusted_purchase_weight, 0)
    days_on_feed = max(gain_needed / adg, 0)

    feed_cost = (gain_needed / 100) * cost_of_gain
    yardage_cost = days_on_feed * yardage_per_day
    sale_revenue = (sale_weight / 100) * sale_price

    estimated_non_purchase_cost = (
        feed_cost
        + yardage_cost
        + freight
        + vet_cost
        + lrp_cost
        + risk_cost
    )

    estimated_breakeven_purchase_cost = sale_revenue - estimated_non_purchase_cost

    estimated_interest_cost = (
        estimated_breakeven_purchase_cost
        * (interest_rate / 100)
        * (days_on_feed / 365)
    )

    breakeven_purchase_cost = sale_revenue - (
        feed_cost
        + yardage_cost
        + freight
        + vet_cost
        + lrp_cost
        + estimated_interest_cost
        + risk_cost
    )

    breakeven_bid = breakeven_purchase_cost / safe_purchase_weight * 100

else:
    adg = 0
    risk_cost = 0
    shrink_pct = 0
    adjusted_purchase_weight = 0
    gain_needed = 0
    days_on_feed = 0
    feed_cost = 0
    yardage_cost = 0
    sale_revenue = 0
    estimated_interest_cost = 0
    breakeven_bid = 0

bid_price = st.session_state.get("bid_price") or 0

if safe_purchase_weight > 0:
    purchase_cost_per_head = (safe_purchase_weight / 100) * bid_price
    purchase_cost_per_lb = purchase_cost_per_head / safe_purchase_weight
    total_purchase_dollars = purchase_cost_per_head * safe_head_count
    total_purchase_weight = safe_purchase_weight * safe_head_count
    margin = breakeven_bid - bid_price

    interest_cost = (
        purchase_cost_per_head
        * (interest_rate / 100)
        * (days_on_feed / 365)
    )

    total_cost = (
        purchase_cost_per_head
        + feed_cost
        + yardage_cost
        + freight
        + vet_cost
        + lrp_cost
        + interest_cost
        + risk_cost
    )

    profit = sale_revenue - total_cost

    if sale_weight > 0:
        breakeven_sale_price = total_cost / sale_weight * 100
    else:
        breakeven_sale_price = 0

else:
    purchase_cost_per_head = 0
    purchase_cost_per_lb = 0
    total_purchase_dollars = 0
    total_purchase_weight = 0
    margin = 0
    interest_cost = 0
    total_cost = 0
    profit = 0
    breakeven_sale_price = 0

if margin > 5:
    status = "GOOD BUY"
    margin_color = "green"
elif margin >= 0:
    status = "NEAR BREAKEVEN"
    margin_color = "orange"
else:
    status = "OVER BREAKEVEN"
    margin_color = "red"

profit_color = "green" if profit >= 0 else "red"

# --------------------------------------------------
# AUCTION SCREEN
# --------------------------------------------------

st.markdown('<div class="small-title">Ringside</div>', unsafe_allow_html=True)

if "bid_price" not in st.session_state:
    st.session_state.bid_price = 0.0

bid_price = st.number_input(
    "Current Bid, $/cwt",
    min_value=0.00,
    step=1.00,
    key="bid_price",
    placeholder="Enter bid"
)

bid_price = st.session_state.get("bid_price") or 0

# Recalculate after manual bid entry
if safe_purchase_weight > 0:
    purchase_cost_per_head = (safe_purchase_weight / 100) * bid_price
    purchase_cost_per_lb = purchase_cost_per_head / safe_purchase_weight
    total_purchase_dollars = purchase_cost_per_head * safe_head_count
    total_purchase_weight = safe_purchase_weight * safe_head_count
    margin = breakeven_bid - bid_price

    interest_cost = (
        purchase_cost_per_head
        * (interest_rate / 100)
        * (days_on_feed / 365)
    )

    total_cost = (
        purchase_cost_per_head
        + feed_cost
        + yardage_cost
        + freight
        + vet_cost
        + lrp_cost
        + interest_cost
        + risk_cost
    )

    profit = sale_revenue - total_cost

    if sale_weight > 0:
        breakeven_sale_price = total_cost / sale_weight * 100
    else:
        breakeven_sale_price = 0

else:
    purchase_cost_per_head = 0
    purchase_cost_per_lb = 0
    total_purchase_dollars = 0
    total_purchase_weight = 0
    margin = 0
    interest_cost = 0
    total_cost = 0
    profit = 0
    breakeven_sale_price = 0
if margin > 5:
    status = "GOOD BUY"
    margin_color = "green"
elif margin >= 0:
    status = "NEAR BREAKEVEN"
    margin_color = "orange"
else:
    status = "OVER BREAKEVEN"
    margin_color = "red"

profit_color = "green" if profit >= 0 else "red"

st.markdown(
    f"""
    <div class="hero-card">
        <div class="hero-label">Breakeven</div>
        <div class="hero-value">${breakeven_bid:,.2f}</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.html(
    f"""
    <div class="metric-grid">
        <div class="metric-card">
            <div class="metric-label">Spread</div>
            <div class="metric-value" style="color:{margin_color};">${margin:,.2f}</div>
        </div>

        <div class="metric-card">
            <div class="metric-label">Profit/Head</div>
            <div class="metric-value" style="color:{profit_color};">${profit:,.0f}</div>
        </div>

        <div class="metric-card">
            <div class="metric-label">$/Head</div>
            <div class="metric-value">${purchase_cost_per_head:,.0f}</div>
        </div>

        <div class="metric-card">
            <div class="metric-label">$/lb</div>
            <div class="metric-value">${purchase_cost_per_lb:,.2f}</div>
        </div>
    </div>
    """
)

# Bid gauge: green profit on left, red loss on right
gauge_value = bid_price - breakeven_bid
gauge_min = -10
gauge_max = 10
gauge_position = max(gauge_min, min(gauge_value, gauge_max))
gauge_percent = 50 + (gauge_position * 5)

st.markdown(
    f"""
    <div style="
        height:28px;
        border-radius:999px;
        background:linear-gradient(90deg, #0f8f3a 0%, #8cc63e 35%, #f4d03f 50%, #f39c12 70%, #c0392b 100%);
        position:relative;
        box-shadow: inset 0 1px 3px rgba(0,0,0,0.25);
    ">
        <div style="
            position:absolute;
            left:{gauge_percent}%;
            top:-2px;
            transform:translateX(-50%);
            width:5px;
            height:28px;
            background:#111;
            border-radius:4px;
            box-shadow:0 1px 4px rgba(0,0,0,0.45);
        "></div>
    </div>

    <div style="
        display:flex;
        justify-content:space-between;
        font-size:0.72rem;
        color:#666;
        margin-top:2px;
        margin-bottom:8px;
        font-weight:700;
    ">
        <span>PROFIT</span>
        <span>BREAKEVEN</span>
        <span>LOSS</span>
    </div>
    """,
    unsafe_allow_html=True
)

plus5, plus1, minus5, minus1 = st.columns(4, gap="small")

with plus5:
    st.button("-5", use_container_width=True, on_click=change_bid, args=(-5,))

with plus1:
    st.button("+5", use_container_width=True, on_click=change_bid, args=(5,))

with minus5:
    st.button("-1", use_container_width=True, on_click=change_bid, args=(-1,))

with minus1:
    st.button("+1", use_container_width=True, on_click=change_bid, args=(1,))

buy_col, pass_col = st.columns(2, vertical_alignment="center", gap="small")

with buy_col:
    bought_clicked = st.button(
        "BOUGHT",
        type="primary",
        width="stretch"
    )

with pass_col:
    passed_clicked = st.button(
        "PASSED",
        type="tertiary",
        width="stretch"
    )

if bought_clicked:
    if safe_head_count > 0 and safe_purchase_weight > 0 and bid_price > 0:
        st.session_state.purchases.append({
            "Date": purchase_date.strftime("%Y-%m-%d"),
            "Lot": lot_number,
            "Head": safe_head_count,
            "Sex": sex,
            "Weight": safe_purchase_weight,
            "Total Weight": total_purchase_weight,
            "Bid $/cwt": bid_price,
            "$/head": purchase_cost_per_head,
            "$/lb": purchase_cost_per_lb,
            "Total $": total_purchase_dollars,
            "Risk": risk,
            "Flesh": flesh,
            "Breakeven $/cwt": breakeven_bid,
            "Profit $/head": profit,
            "Margin $/cwt": margin,
            "Status": status
        })
        reset_lot()
        st.rerun()
    else:
        st.error("Enter head count, weight, and bid before marking Bought.")

if passed_clicked:
    reset_lot()
    st.rerun()

# --------------------------------------------------
# LAST PURCHASE
# --------------------------------------------------

if st.session_state.purchases:
    last = st.session_state.purchases[-1]
    last_profit = last.get("Profit $/head", 0)
    last_profit_color = "green" if last_profit >= 0 else "red"

    st.markdown('<div class="small-title">Last Purchase</div>', unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="purchase-card">
            <div class="purchase-title">Lot {last["Lot"]} — {last["Head"]:,.0f} hd @ {last["Weight"]:,.0f} lb</div>
            <div class="purchase-line">Bid ${last["Bid $/cwt"]:,.2f}/cwt • Total ${last["Total $"]:,.0f}</div>
            <div class="purchase-profit" style="color:{last_profit_color};">Margin ${last["Margin $/cwt"]:,.2f}/cwt • Profit ${last_profit:,.0f}/head</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("Undo Last Purchase", width="stretch"):
        st.session_state.purchases.pop()
        st.rerun()

# --------------------------------------------------
# PURCHASE LOG
# --------------------------------------------------

if st.session_state.purchases:
    purchases_df = pd.DataFrame(st.session_state.purchases)

    total_head = purchases_df["Head"].sum()
    total_weight = purchases_df["Total Weight"].sum()
    total_dollars = purchases_df["Total $"].sum()

    average_weight = total_weight / total_head if total_head > 0 else 0
    average_dollars_per_head = total_dollars / total_head if total_head > 0 else 0
    average_dollars_per_lb = total_dollars / total_weight if total_weight > 0 else 0
    average_dollars_per_cwt = average_dollars_per_lb * 100
    average_margin = purchases_df["Margin $/cwt"].mean()
    average_profit = purchases_df["Profit $/head"].mean()

    summary_col1, summary_col2, summary_col3 = st.columns(3)
    summary_col1.metric("Head", f"{total_head:,.0f}")
    summary_col2.metric("Avg Wt", f"{average_weight:,.0f}")
    summary_col3.metric("Avg Bid", f"${average_dollars_per_cwt:,.2f}")

    summary_col4, summary_col5 = st.columns(2)
    summary_col4.metric("Total $", f"${total_dollars:,.0f}")
    summary_col5.metric("Avg Profit", f"${average_profit:,.0f}")

    st.markdown('<div class="small-title">Purchase Log</div>', unsafe_allow_html=True)

    for _, row in purchases_df.iloc[::-1].iterrows():
        row_profit = row.get("Profit $/head", 0)
        row_profit_color = "green" if row_profit >= 0 else "red"

        st.markdown(
            f"""
            <div class="purchase-card">
                <div class="purchase-title">Lot {row["Lot"]} — {row["Head"]:,.0f} hd @ {row["Weight"]:,.0f} lb</div>
                <div class="purchase-line">Bid ${row["Bid $/cwt"]:,.2f}/cwt • ${row["$/head"]:,.0f}/head • Total ${row["Total $"]:,.0f}</div>
                <div class="purchase-line">{row["Sex"]} • {row["Risk"]} risk • {row["Flesh"]}</div>
                <div class="purchase-profit" style="color:{row_profit_color};">Margin ${row["Margin $/cwt"]:,.2f}/cwt • Profit ${row_profit:,.0f}/head • {row["Status"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    csv = purchases_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Purchase Log CSV",
        data=csv,
        file_name=f"cattle_purchase_log_{purchase_date.strftime('%Y-%m-%d')}.csv",
        mime="text/csv",
        width="stretch"
    )

    with st.expander("Full table", expanded=False):
        st.dataframe(purchases_df, width="stretch")

    if st.button("Clear Purchase Log", width="stretch"):
        st.session_state.purchases = []
        st.rerun()

# --------------------------------------------------
# COST BREAKDOWN
# --------------------------------------------------

with st.expander("Cost Breakdown", expanded=False):
    st.write(f"Purchase cost: ${purchase_cost_per_head:,.2f}/head")
    st.write(f"Feed cost: ${feed_cost:,.2f}/head")
    st.write(f"Yardage: ${yardage_cost:,.2f}/head")
    st.write(f"Freight: ${freight:,.2f}/head")
    st.write(f"Veterinary: ${vet_cost:,.2f}/head")
    st.write(f"LRP / Hedge cost: ${lrp_cost:,.2f}/head")
    st.write(f"Interest: ${interest_cost:,.2f}/head")
    st.write(f"Risk adjustment: ${risk_cost:,.2f}/head")
    st.write(f"Shrink: {shrink_pct * 100:.1f}%")
    st.write(f"Adjusted starting weight: {adjusted_purchase_weight:,.0f} lb")
    st.write(f"Gain needed: {gain_needed:,.0f} lb")
    st.write(f"Days on feed: {days_on_feed:,.0f}")
    st.write(f"Projected sale weight: {sale_weight:,.0f} lb")
    st.write(f"Projected profit/loss at current bid: ${profit:,.2f}/head")
    st.write(f"Breakeven sale price at current bid: ${breakeven_sale_price:,.2f}/cwt")
