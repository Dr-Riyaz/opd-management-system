import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="OPD Management System",
    layout="wide"
)

st.title("🏥 OPD Management System")

# =========================
# LOAD CSV
# =========================

columns = [
    "Date",
    "Name",
    "Age (Years)",
    "Gender",
    "Address",
    "Mobile",
    "BP (mmHg)",
    "Pulse (b/m)",
    "Temperature (°F)",
    "Spo2 (%)",
    "Sugar (mg/dL)",
    "Diagnosis",
    "Treatment",
    "Risk"
]

try:
    df = pd.read_csv("patients.csv")
except:
    df = pd.DataFrame(columns=columns)
    df.to_csv("patients.csv", index=False)

# =========================
# ADD NEW PATIENT
# =========================

st.header("➕ Add New Patient")

col1, col2 = st.columns(2)

with col1:

    visit_date = st.date_input(
        "Visit Date",
        format="DD/MM/YYYY"
    )

    name = st.text_input("Patient Name")

    age = st.number_input(
        "Age (Years)",
        min_value=0,
        step=1
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female", "Other"]
    )

    address = st.text_input("Address")

    mobile = st.text_input("Mobile Number")

    bp = st.text_input("BP (mmHg)")

with col2:

    pulse = st.number_input(
        "Pulse (b/m)",
        min_value=0
    )

    temperature = st.number_input(
        "Temperature (°F)",
        value=98.6
    )

    spo2 = st.number_input(
        "Spo2 (%)",
        min_value=0,
        max_value=100
    )

    sugar = st.number_input(
        "Sugar (mg/dL)",
        min_value=0
    )

diagnosis = st.text_input("Diagnosis")

treatment = st.text_area("Treatment")

# =========================
# SAVE PATIENT
# =========================

if st.button("💾 Save Patient"):

    if sugar > 250 or spo2 < 90:
        risk = "Critical"
    elif sugar > 180 or spo2 < 95:
        risk = "High"
    else:
        risk = "Normal"

    new_patient = {
        "Date": visit_date.strftime("%d-%m-%Y"),
        "Name": name,
        "Age (Years)": int(age),
        "Gender": gender,
        "Address": address,
        "Mobile": mobile,
        "BP (mmHg)": bp,
        "Pulse (b/m)": pulse,
        "Temperature (°F)": temperature,
        "Spo2 (%)": spo2,
        "Sugar (mg/dL)": sugar,
        "Diagnosis": diagnosis,
        "Treatment": treatment,
        "Risk": risk
    }

    df.loc[len(df)] = new_patient

    df.to_csv(
        "patients.csv",
        index=False
    )

    st.success(
        "✅ Patient Saved Successfully"
    )

# Reload latest data
df = pd.read_csv("patients.csv")

# =========================
# DASHBOARD
# =========================

st.divider()

st.header("📊 Dashboard")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Patients",
    len(df)
)

col2.metric(
    "Normal",
    len(df[df["Risk"] == "Normal"])
)

col3.metric(
    "High Risk",
    len(df[df["Risk"] == "High"])
)

col4.metric(
    "Critical",
    len(df[df["Risk"] == "Critical"])
)

# =========================
# SEARCH PATIENT
# =========================

st.divider()

st.header("🔍 Search Patient")

search = st.text_input(
    "Search by Name or Mobile"
)

if search:

    result = df[
        df["Name"]
        .astype(str)
        .str.contains(
            search,
            case=False,
            na=False
        )
        |
        df["Mobile"]
        .astype(str)
        .str.contains(
            search,
            na=False
        )
    ]

    st.dataframe(
        result,
        use_container_width=True
    )

# =========================
# HIGH RISK PATIENTS
# =========================

st.divider()

st.header("🚨 High Risk Patients")

high_risk = df[
    df["Risk"] != "Normal"
]

st.dataframe(
    high_risk,
    use_container_width=True
)

# =========================
# RISK SUMMARY
# =========================

st.divider()

st.header("📈 Risk Summary")

risk_count = df["Risk"].value_counts()

st.write(risk_count)

st.bar_chart(risk_count)

# =========================
# ALL PATIENTS
# =========================

st.divider()

st.header("📋 All Patients")

st.dataframe(
    df,
    use_container_width=True
)

st.write(
    "Total Patients:",
    len(df)
)

# =========================
# DOWNLOAD CSV
# =========================

st.divider()

csv = df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="📥 Download Patients CSV",
    data=csv,
    file_name="patients.csv",
    mime="text/csv"
)