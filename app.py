import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ── Page Config (must be first Streamlit command) ──────────────────────────
st.set_page_config(
    page_title="Andrew Lu | Interactive Resume",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Data ───────────────────────────────────────────────────────────────────
SKILLS = pd.DataFrame(
    [
        {"Category": "Programming", "Skill": "Python", "Proficiency": 95},
        {"Category": "Programming", "Skill": "SQL", "Proficiency": 90},
        {"Category": "Programming", "Skill": "R", "Proficiency": 75},
        {"Category": "Programming", "Skill": "HTML/CSS", "Proficiency": 70},
        {"Category": "Programming", "Skill": "JavaScript", "Proficiency": 65},
        {"Category": "Programming", "Skill": "VBA", "Proficiency": 60},
        {"Category": "Visualization", "Skill": "Power BI", "Proficiency": 90},
        {"Category": "Visualization", "Skill": "Tableau", "Proficiency": 80},
        {"Category": "Visualization", "Skill": "Streamlit", "Proficiency": 85},
        {"Category": "Visualization", "Skill": "Visio / draw.io", "Proficiency": 75},
        {"Category": "Data Technologies", "Skill": "Databricks", "Proficiency": 85},
        {"Category": "Data Technologies", "Skill": "Snowflake", "Proficiency": 80},
        {"Category": "Data Technologies", "Skill": "Apache Spark", "Proficiency": 70},
        {"Category": "Cloud", "Skill": "Azure", "Proficiency": 75},
        {"Category": "Software", "Skill": "Excel", "Proficiency": 95},
        {"Category": "Software", "Skill": "Jira", "Proficiency": 80},
        {"Category": "Software", "Skill": "Git & GitHub", "Proficiency": 85},
        {"Category": "Software", "Skill": "SAP", "Proficiency": 65},
        {"Category": "Software", "Skill": "Salesforce CRM", "Proficiency": 60},
    ]
)

EXPERIENCE = [
    {
        "Role": "Data Scientist Intern",
        "Company": "Canadian Tire Corporation",
        "Location": "Toronto, Canada",
        "Period": "Jan 2025 – Present",
        "Start": "2025-01-01",
        "End": "2026-03-01",
        "Bullets": [
            "Extracted and transformed promotion, product, and weekly retail sales data; performed comprehensive EDA, feature engineering, and prepared master dataset on Azure Databricks.",
            "Created hierarchical clustering model with 10 years of weather and transaction data, identifying geographic regions with similar climate and customer behavior.",
            "Built retail sales elasticity and prediction model with LightGBM; created comprehensive Power BI dashboard for forecasting and financial planning teams.",
        ],
        "Tags": ["Python", "Databricks", "Azure", "LightGBM", "Power BI"],
    },
    {
        "Role": "Business Analyst Intern",
        "Company": "Capgemini",
        "Location": "Shanghai, China",
        "Period": "Jun 2024 – Aug 2024",
        "Start": "2024-06-01",
        "End": "2024-08-31",
        "Bullets": [
            "Developed 25+ process diagrams using Visio and proposed three key changes, improving invoice processing time by 15%.",
            "Assisted data engineers on ELT pipelines with Apache Airflow; automated document processing and data extraction.",
            "Built 10+ executive dashboards with P&L statements connecting GL, sales, and inventory modules with Power BI.",
        ],
        "Tags": ["Visio", "Apache Airflow", "Power BI", "ELT"],
    },
    {
        "Role": "Research Executive Intern",
        "Company": "Kantar",
        "Location": "Beijing, China",
        "Period": "May 2023 – Aug 2023",
        "Start": "2023-05-01",
        "End": "2023-08-31",
        "Bullets": [
            "Engaged in research for the Chinese smartphone market with machine learning methods, contributing to two comprehensive project reports.",
            "Performed data cleaning, feature engineering, and EDA on 50,000+ raw customer data points on Snowflake.",
            "Employed K-Means Clustering for customer segmentation with scikit-learn, defining five customer segments with detailed personas.",
        ],
        "Tags": ["Python", "Snowflake", "scikit-learn", "K-Means"],
    },
]

EDUCATION = pd.DataFrame(
    [
        {
            "Degree": "Master of Management Analytics",
            "Institution": "Rotman School of Management, University of Toronto",
            "Year": 2026,
            "Highlights": "1st Place – Toronto Police Data Analytics Competition\n2nd Place – Meta Digital Growth Strategy\n2nd Place – Calian Data Analytics",
        },
        {
            "Degree": "Bachelor of Commerce",
            "Institution": "University of Toronto (Rotman Commerce)",
            "Year": 2025,
            "Highlights": "Specialist in Management (Finance & Data Science) – Minor in Statistics",
        },
    ]
)

CERTIFICATIONS = pd.DataFrame(
    [
        {
            "Certification": "Databases and SQL for Data Science",
            "Issuer": "IBM",
            "Year": 2023,
        },
        {
            "Certification": "Introduction to Tableau",
            "Issuer": "DataCamp",
            "Year": 2024,
        },
    ]
)

# ── Sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/resume.png", width=80)
    st.title("Navigation")
    st.markdown("---")

    # Widget 1: Skill Category Filter
    skill_categories = ["All"] + sorted(SKILLS["Category"].unique().tolist())
    selected_category = st.selectbox(
        "🔧 Filter Skills by Category",
        options=skill_categories,
        index=0,
        help="Choose a category to filter the skills table and chart.",
    )

    st.markdown("---")

    # Widget 2: Experience Selector
    role_labels = [f"{e['Role']} @ {e['Company']}" for e in EXPERIENCE]
    selected_role = st.radio(
        "💼 Select Experience to View",
        options=role_labels,
        index=0,
        help="Pick a role to see detailed information.",
    )

    st.markdown("---")

    # Widget 3: Year Range Slider
    year_range = st.slider(
        "📅 Experience Timeline Range",
        min_value=2023,
        max_value=2026,
        value=(2023, 2026),
        step=1,
        help="Adjust the year range to filter the experience timeline.",
    )

    st.markdown("---")
    st.caption("Built with Streamlit · Zhitao (Andrew) Lu")

# ── Header ─────────────────────────────────────────────────────────────────
st.title("Zhitao (Andrew) Lu")
col_contact1, col_contact2 = st.columns(2)
with col_contact1:
    st.markdown("📧 andrewzt.lu@rotman.utoronto.ca")
with col_contact2:
    st.markdown("🔗 [LinkedIn](https://www.linkedin.com/in/andrew-zhitao-lu/)")

st.markdown(
    """
    > Data analytics, business intelligence, and technology consulting professional.
    > Experienced in machine learning, operations analytics, and digital transformation.
    > Proficient in Python, SQL, Power BI, and Databricks. Pursuing Azure certification.
    """
)

st.markdown("---")

# ── Key Metrics ────────────────────────────────────────────────────────────
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.metric(label="Work Experiences", value="3")
with m2:
    st.metric(label="Technical Skills", value=str(len(SKILLS)))
with m3:
    st.metric(label="Certifications", value=str(len(CERTIFICATIONS)))
with m4:
    st.metric(label="Competitions Won", value="3")

st.markdown("---")

# ── Technical Skills ───────────────────────────────────────────────────────
st.header("🔧 Technical Skills")

if selected_category == "All":
    filtered_skills = SKILLS.copy()
else:
    filtered_skills = SKILLS[SKILLS["Category"] == selected_category].copy()

col_table, col_chart = st.columns([2, 3])

with col_table:
    st.subheader("Skills Table")
    st.dataframe(
        filtered_skills[["Category", "Skill", "Proficiency"]],
        use_container_width=True,
        hide_index=True,
        column_config={
            "Proficiency": st.column_config.ProgressColumn(
                "Proficiency",
                help="Self-assessed proficiency (0–100)",
                min_value=0,
                max_value=100,
                format="%d%%",
            ),
        },
    )

with col_chart:
    st.subheader("Proficiency Chart")
    fig_skills = px.bar(
        filtered_skills.sort_values("Proficiency", ascending=True),
        x="Proficiency",
        y="Skill",
        color="Category",
        orientation="h",
        range_x=[0, 100],
        color_discrete_sequence=px.colors.qualitative.Set2,
    )
    fig_skills.update_layout(
        height=max(350, len(filtered_skills) * 30),
        margin=dict(l=0, r=0, t=10, b=0),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        yaxis_title="",
        xaxis_title="Proficiency (%)",
    )
    st.plotly_chart(fig_skills, use_container_width=True)

st.markdown("---")

# ── Education ──────────────────────────────────────────────────────────────
st.header("🎓 Education")

for _, row in EDUCATION.iterrows():
    st.subheader(f"{row['Degree']} ({row['Year']})")
    st.write(f"**{row['Institution']}**")
    st.markdown(row["Highlights"].replace("\n", "  \n"))

st.subheader("Certifications")
st.dataframe(
    CERTIFICATIONS,
    use_container_width=True,
    hide_index=True,
)

st.markdown("---")

# ── Professional Experience (interactive) ──────────────────────────────────
st.header("💼 Professional Experience")

selected_idx = role_labels.index(selected_role)
exp = EXPERIENCE[selected_idx]

col_role, col_meta = st.columns([3, 1])
with col_role:
    st.subheader(f"{exp['Role']}")
    st.write(f"**{exp['Company']}** · {exp['Location']}")
    st.caption(exp["Period"])
with col_meta:
    st.markdown("**Key Technologies**")
    for tag in exp["Tags"]:
        st.code(tag, language=None)

for bullet in exp["Bullets"]:
    st.markdown(f"- {bullet}")

st.markdown("---")

# ── Technical Projects ─────────────────────────────────────────────────────
st.header("🛠️ Technical Projects")

st.subheader("Maple Leaf Foods – Supply Chain Analytics Practicum (2024)")
st.write(
    "Investigated root causes for supply chain challenges for meat products. "
    "Analyzed 1,500+ SKUs with time-series predictive analysis in Python and R, "
    "built KPI dashboards with Streamlit and Power BI. **Improved forecast accuracy by 12%.**"
)

st.markdown("---")

# ── Experience Timeline ────────────────────────────────────────────────────
st.header("📅 Experience Timeline")

timeline_data = []
for exp_item in EXPERIENCE:
    start = datetime.strptime(exp_item["Start"], "%Y-%m-%d")
    end = datetime.strptime(exp_item["End"], "%Y-%m-%d")
    timeline_data.append(
        {
            "Role": exp_item["Role"],
            "Company": exp_item["Company"],
            "Start": start,
            "End": end,
            "Label": f"{exp_item['Role']} @ {exp_item['Company']}",
        }
    )

timeline_df = pd.DataFrame(timeline_data)

# Filter by year range slider
range_start = datetime(year_range[0], 1, 1)
range_end = datetime(year_range[1], 12, 31)
timeline_df = timeline_df[
    (timeline_df["End"] >= range_start) & (timeline_df["Start"] <= range_end)
]

if not timeline_df.empty:
    fig_timeline = px.timeline(
        timeline_df,
        x_start="Start",
        x_end="End",
        y="Label",
        color="Company",
        color_discrete_sequence=px.colors.qualitative.Pastel,
    )
    fig_timeline.update_layout(
        height=250,
        margin=dict(l=0, r=0, t=10, b=0),
        xaxis_title="",
        yaxis_title="",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig_timeline.update_yaxes(autorange="reversed")
    st.plotly_chart(fig_timeline, use_container_width=True)
else:
    st.info("No experience entries in the selected year range.")

st.markdown("---")
st.caption("© 2026 Zhitao (Andrew) Lu · Built with Streamlit")
