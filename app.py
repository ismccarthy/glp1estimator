# VERSON 1.00

# app.py
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Mounjaro Dose & Cost Calculator | Health, Rebuilt",
    page_icon="💪",
    layout="centered"
)

# -----------------------------
# Helper functions
# -----------------------------

def money(x, currency="$"):
    return f"{currency}{x:,.2f}"

def safe_div(a, b):
    return a / b if b else 0


# -----------------------------
# Header
# -----------------------------

# st.caption("Metrics to Rebuild Strength & Health")

# st.subheader("Mounjaro Dose & Cost Estimator")

st.markdown(
    "<h2 style='font-size:42px;'>Mounjaro Dose & Cost Estimator</h2>",
    unsafe_allow_html=True
)

st.warning(
    "For educational modelling purposes only. This is not a reccommendation to "
    "change your dose contrary to medical advice. "
    "Always follow your prescriber’s instructions."
)

# -----------------------------
# Inputs
# -----------------------------

st.header("1. Mounjaro KwikPen - cost and strength")

currency = st.selectbox("Currency", ["$", "£", "€"], index=0)

pen_price = st.number_input(
    "Cost",
    min_value=0.0,
    value=390.0,
    step=5.0
)

pen_strength = st.selectbox(
    "Dose strength (mg)",
    [2.5, 5.0, 7.5, 10.0, 12.5, 15.0],
    index=1,
    format_func=lambda x: f"{x:g} mg"
)

st.header("2. Effective dose strength and frequency")

target_dose = st.number_input(
    "Dose (mg)",
    min_value=0.0,
    value=5.0,
    step=0.25,
    format="%.2f"
)

dose_frequency_days = st.number_input(
    "Dose frequency (days)",
    min_value=1,
    value=7,
    step=1
)

use_5th_dose = st.checkbox(
    "Using residual '5th dose'?",
    value=False
)

doses_per_pen = 5 if use_5th_dose else 4

if use_5th_dose:
    st.caption(
        "Using any 'residual' medication is against manufacturer guidance. "
        "This is for modelling purposes only."
    )

# -----------------------------
# Calculations
# -----------------------------

# Effective use: 4 or 5 doses depending on checkbox
total_mg_per_pen = pen_strength * doses_per_pen
cost_per_mg = safe_div(pen_price, total_mg_per_pen)

target_doses_available = safe_div(total_mg_per_pen, target_dose)
target_days_per_pen = target_doses_available * dose_frequency_days
weeks_per_pen_target = target_days_per_pen / 7

cost_per_target_dose = safe_div(pen_price, target_doses_available)
weekly_cost_target = cost_per_target_dose * (7 / dose_frequency_days)
monthly_cost_target = weekly_cost_target * 52 / 12
annual_cost_target = weekly_cost_target * 52

# Standard labelled use: always 4 doses every 7 days
labelled_doses_per_pen = 4
labelled_total_mg_per_pen = pen_strength * labelled_doses_per_pen
labelled_doses_available = labelled_doses_per_pen
labelled_dose_frequency_days = 7
labelled_days_per_pen = labelled_doses_available * labelled_dose_frequency_days
weeks_per_pen_labelled = labelled_days_per_pen / 7

cost_per_labelled_dose = safe_div(pen_price, labelled_doses_available)
weekly_cost_labelled = cost_per_labelled_dose * (7 / labelled_dose_frequency_days)
monthly_cost_labelled = weekly_cost_labelled * 52 / 12
annual_cost_labelled = weekly_cost_labelled * 52

# -----------------------------
# Outputs
# -----------------------------

st.header("Results")

col1, col2 = st.columns(2)

with col1:
    st.metric("Weeks per pen", f"{weeks_per_pen_target:.1f}")
    st.metric("Doses per pen", f"{target_doses_available:.1f}")
    # st.metric("Total mg from pen", f"{total_mg_per_pen:g} mg")
    st.metric("Cost per dose", money(cost_per_target_dose, currency))

with col2:
    st.metric("Weekly cost", money(weekly_cost_target, currency))
    st.metric("Monthly cost", money(monthly_cost_target, currency))
    st.metric("Annual cost", money(annual_cost_target, currency))

st.subheader("Comparison table")

results = pd.DataFrame([
    {
        "Scenario": "Standard labelled use",
        "Dose": f"{pen_strength:g} mg",
        "Frequency": "Every 7 days",
        "Doses per pen": labelled_doses_per_pen,
        "Weeks per pen": weeks_per_pen_labelled,
        "Cost per dose": cost_per_labelled_dose,
        "Weekly cost": weekly_cost_labelled,
        "Monthly cost": monthly_cost_labelled,
        "Annual cost": annual_cost_labelled,
    },
    {
        "Scenario": "Effective use",
        "Dose": f"{target_dose:g} mg",
        "Frequency": f"Every {dose_frequency_days} days",
        "Doses per pen": target_doses_available,
        "Weeks per pen": weeks_per_pen_target,
        "Cost per dose": cost_per_target_dose,
        "Weekly cost": weekly_cost_target,
        "Monthly cost": monthly_cost_target,
        "Annual cost": annual_cost_target,
    }
])

display_df = results.copy()

for col in ["Cost per dose", "Weekly cost", "Monthly cost", "Annual cost"]:
    display_df[col] = display_df[col].apply(lambda x: money(x, currency))

display_df["Doses per pen"] = display_df["Doses per pen"].apply(lambda x: f"{x:.1f}")
display_df["Weeks per pen"] = display_df["Weeks per pen"].apply(lambda x: f"{x:.1f}")

st.dataframe(display_df, use_container_width=True, hide_index=True)

# -----------------------------
# Download report
# -----------------------------

st.header("Download summary")

summary_lines = [
    "Health, Rebuilt",
    "Mounjaro Dose & Cost Calculator",
    "",
    f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
    "",
    "Inputs",
    f"Pen strength: {pen_strength:g} mg",
    f"Price per pen: {money(pen_price, currency)}",
    f"Effective-use doses per pen: {doses_per_pen}",
    f"Total mg from pen: {total_mg_per_pen:g} mg",
    f"Required dose: {target_dose:g} mg",
    f"Dose frequency: every {dose_frequency_days} days",
    "",
    "Results",
    f"Estimated doses available from pen: {target_doses_available:.1f}",
    f"Estimated days per pen: {target_days_per_pen:.1f}",
    f"Estimated weeks per pen: {weeks_per_pen_target:.1f}",
    f"Cost per dose: {money(cost_per_target_dose, currency)}",
    f"Estimated weekly cost: {money(weekly_cost_target, currency)}",
    f"Estimated monthly cost: {money(monthly_cost_target, currency)}",
    f"Estimated annual cost: {money(annual_cost_target, currency)}",
    "",
    "Disclaimer",
    "For educational modelling purposes only. This is not a reccommendation to "
    "change your dose contrary to medical advice. "
    "Always follow your prescriber’s instructions."
]

summary_text = "\n".join(summary_lines)

st.download_button(
    label="Download summary",
    data=summary_text,
    file_name="mounjaro_dose_cost_summary.txt",
    mime="text/plain"
)

# -----------------------------
# Footer
# -----------------------------

st.divider()

st.caption(
    "Health, Rebuilt — Metrics to Rebuild Strength & Health. "
    "This tool is for educational and financial planning purposes only."
)