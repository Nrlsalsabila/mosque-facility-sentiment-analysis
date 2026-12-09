
from pathlib import Path
import re

import streamlit as st
import pandas as pd
import plotly.express as px


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Mosque Insights | Research Dashboard",
    page_icon="🕌",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. FILE PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "mosque facilities analysis csv.csv"

# ============================================================
# 3. COLOUR PALETTE
# ============================================================

PINK = "#D6B56D"
PINK_DARK = "#245B46"
PINK_LIGHT = "#EAF2ED"
PINK_PALE = "#F5F8F5"

NAVY = "#173D31"
TEXT = "#36443D"
MUTED = "#738079"

WHITE = "#FFFFFF"
BACKGROUND = "#F7F9F7"
BORDER = "#E2E9E4"

GREEN = "#5E9274"
ORANGE = "#D6A251"
RED = "#C66F70"
PURPLE = "#8177A5"


# ============================================================
# 4. CUSTOM CSS
# ============================================================

st.markdown(
    f"""
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
    );

    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
        color: {TEXT};
    }}

    .stApp {{
        color: {TEXT};
        background:
            radial-gradient(
                circle at 84% 7%,
                rgba(214, 181, 109, 0.22) 0,
                transparent 29%
            ),
            radial-gradient(
                circle at 5% 34%,
                rgba(36, 91, 70, 0.10) 0,
                transparent 34%
            ),
            linear-gradient(
                140deg,
                #EDF4EF 0%,
                #F8F9F6 48%,
                #EEF3EF 100%
            );
        background-attachment: fixed;
    }}

    .stApp [data-testid="stMarkdownContainer"] p,
    .stApp [data-testid="stMarkdownContainer"] h1,
    .stApp [data-testid="stMarkdownContainer"] h2,
    .stApp [data-testid="stMarkdownContainer"] h3,
    .stApp [data-testid="stMarkdownContainer"] h4,
    .stApp [data-testid="stMarkdownContainer"] h5 {{
        color: {TEXT} !important;
    }}

    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] label {{
        color: {TEXT} !important;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    #MainMenu {{
        visibility: hidden;
    }}

    footer {{
        visibility: hidden;
    }}

    [data-testid="stSidebar"] {{
        background-color: {PINK_PALE};
        border-right: 1px solid {BORDER};
    }}

    [data-testid="stSidebar"] span[data-baseweb="tag"] {{
        background: {PINK_DARK} !important;
        color: {WHITE} !important;
        border-radius: 7px;
    }}

    [data-testid="stSidebar"] span[data-baseweb="tag"] svg {{
        color: {WHITE} !important;
    }}

    [data-testid="stSidebar"] > div:first-child {{
        padding-top: 1.5rem;
    }}

    /* Main content */

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }}

    /* Header */

    .dashboard-header {{
        position: relative;
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 20px;
        min-height: 142px;
        background:
            radial-gradient(
                circle at 90% 15%,
                rgba(214, 181, 109, 0.2) 0,
                transparent 30%
            ),
            linear-gradient(115deg, #173D31 0%, #245B46 72%, #2D6B50 100%);
        border: 1px solid rgba(214, 181, 109, 0.45);
        border-radius: 20px;
        padding: 28px 34px;
        margin-bottom: 24px;
        box-shadow: 0 12px 28px rgba(23, 61, 49, 0.18);
    }}

    .header-brand {{
        display: flex;
        align-items: center;
        gap: 19px;
    }}

    .header-icon {{
        display: flex;
        align-items: center;
        justify-content: center;
        width: 64px;
        height: 64px;
        flex: 0 0 64px;
        border: 1px solid rgba(255, 255, 255, 0.45);
        border-radius: 18px;
        background: {PINK};
        color: {NAVY};
        font-size: 32px;
        box-shadow: 0 7px 16px rgba(12, 42, 30, 0.23);
    }}

    .header-label {{
        color: #EBD393;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 7px;
    }}

    .header-title {{
        color: {WHITE};
        font-size: 35px;
        font-weight: 800;
        margin: 0;
        line-height: 1.12;
        letter-spacing: -0.6px;
    }}

    .header-subtitle {{
        color: #E2ECE5;
        font-size: 15px;
        margin-top: 9px;
        line-height: 1.55;
    }}

    .header-chip {{
        border: 1px solid rgba(255, 255, 255, 0.32);
        border-radius: 999px;
        padding: 11px 16px;
        color: #F7E8BD;
        background: rgba(255, 255, 255, 0.1);
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.2px;
        white-space: nowrap;
    }}

    @media (max-width: 640px) {{
        .dashboard-header {{
            align-items: flex-start;
            flex-direction: column;
            padding: 24px;
        }}

        .header-title {{
            font-size: 29px;
        }}

        .header-subtitle {{
            font-size: 14px;
        }}
    }}

    /* Section heading */

    .section-heading {{
        color: {NAVY};
        font-size: 21px;
        font-weight: 750;
        margin-top: 18px;
        margin-bottom: 5px;
    }}

    .section-description {{
        color: {MUTED};
        font-size: 12px;
        margin-bottom: 20px;
    }}

    /* KPI cards */

    [data-testid="stMetric"] {{
        background: {WHITE};
        border: 1px solid {BORDER};
        border-radius: 13px;
        padding: 17px 19px;
        box-shadow: 0 2px 9px rgba(50, 35, 50, 0.025);
    }}

    [data-testid="stMetricLabel"] {{
        color: {MUTED};
        font-size: 12px;
        font-weight: 600;
    }}

    [data-testid="stMetricValue"] {{
        color: {NAVY};
        font-size: 27px;
        font-weight: 750;
    }}

    /* Horizontal navigation */

    div[role="radiogroup"] {{
        display: grid !important;
        grid-template-columns: repeat(6, minmax(0, 1fr));
        gap: 6px;
        background: #E8F0EA;
        border: 1px solid #CBDACF;
        border-radius: 15px;
        padding: 7px;
        margin-bottom: 25px;
        box-shadow: 0 6px 16px rgba(23, 61, 49, 0.1);
    }}

    div[role="radiogroup"] label[data-baseweb="radio"] {{
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 54px;
        background: {WHITE};
        border: 1px solid #D8E3DB;
        border-radius: 9px;
        color: {NAVY} !important;
        padding: 11px 8px;
        margin: 0;
        transition:
            background-color 0.18s ease,
            border-color 0.18s ease,
            color 0.18s ease,
            box-shadow 0.18s ease;
    }}

    div[role="radiogroup"] label[data-baseweb="radio"] > div:first-child {{
        display: none;
    }}

    div[role="radiogroup"] label[data-baseweb="radio"]:hover {{
        background: #FBF5E7;
        border-color: {PINK};
        color: {NAVY} !important;
    }}

    div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {{
        background: {PINK_DARK};
        border-color: {PINK};
        color: {WHITE} !important;
        font-weight: 800;
        box-shadow: 0 3px 8px rgba(12, 42, 30, 0.2);
    }}

    div[role="radiogroup"] label[data-baseweb="radio"] p {{
        font-size: 15px;
        font-weight: 750;
        margin: 0;
        white-space: nowrap;
    }}

    div[role="radiogroup"] label[data-baseweb="radio"]
    [data-testid="stMarkdownContainer"] p {{
        color: {NAVY} !important;
    }}

    div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked)
    [data-testid="stMarkdownContainer"] p {{
        color: {WHITE} !important;
    }}

    div[role="radiogroup"] label[data-baseweb="radio"]:has(input:focus-visible) {{
        outline: 2px solid {PINK};
        outline-offset: 2px;
    }}

    @media (max-width: 700px) {{
        div[role="radiogroup"] {{
            grid-template-columns: repeat(3, minmax(0, 1fr));
        }}
    }}

    @media (max-width: 420px) {{
        div[role="radiogroup"] {{
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }}
    }}

    /* Select boxes and inputs */

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="textarea"] > div {{
        border-radius: 9px;
        border-color: {BORDER};
        background: {WHITE};
    }}

    /* Dataframe */

    [data-testid="stDataFrame"] {{
        border: 1px solid {BORDER};
        border-radius: 10px;
        overflow: hidden;
    }}

    /* Buttons */

    .stDownloadButton button {{
        background: {PINK_DARK};
        color: {WHITE};
        border: none;
        border-radius: 9px;
        padding: 8px 17px;
        font-weight: 600;
    }}

    .stDownloadButton button:hover {{
        background: {PINK};
        color: {WHITE};
    }}

    /* Divider */

    hr {{
        border-color: {BORDER};
    }}

    /* Footer */

    .dashboard-footer {{
        border-top: 1px solid {BORDER};
        padding-top: 15px;
        margin-top: 35px;
        text-align: center;
        color: {MUTED};
        font-size: 11px;
    }}

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 5. DATA CLEANING FUNCTIONS
# ============================================================

INVALID_VALUES = {
    "",
    "undefined",
    "nan",
    "none",
    "null",
    "nat"
}


def clean_value(value):

    if pd.isna(value):
        return ""

    value = str(value).strip()

    if value.lower() in INVALID_VALUES:
        return ""

    # Remove standalone occurrences of "Undefined"
    value = re.sub(
        r"\bundefined\b",
        "",
        value,
        flags=re.IGNORECASE
    )

    return value.strip()


def clean_dataframe(data):

    data = data.copy()

    for col in data.columns:

        if (
            pd.api.types.is_object_dtype(data[col])
            or pd.api.types.is_string_dtype(data[col])
        ):
            data[col] = data[col].apply(clean_value)

    return data


def split_facilities(value):

    if not value:
        return []

    facilities = re.split(r"[,;|]", str(value))

    return [
        item.strip()
        for item in facilities
        if item.strip()
    ]


def format_number(value):

    return f"{int(value):,}"


# ============================================================
# 6. LOAD DATASET
# ============================================================

@st.cache_data
def load_data(file_path, modified_time):

    data = pd.read_csv(file_path)

    data.columns = [
        str(col).strip().upper()
        for col in data.columns
    ]

    data = clean_dataframe(data)

    return data


if not CSV_PATH.exists():

    st.error(
        "CSV file not found. Please check the file location."
    )

    st.code(str(CSV_PATH))
    st.stop()


try:

    df = load_data(
        str(CSV_PATH),
        CSV_PATH.stat().st_mtime
    )

except Exception as error:

    st.error(f"Unable to load dataset: {error}")
    st.stop()


# ============================================================
# 7. CHECK REQUIRED COLUMNS
# ============================================================

REQUIRED_COLUMNS = [
    "POST_ID",
    "PLATFORM",
    "NEGERI",
    "BANDAR",
    "CLEAN_TEXT",
    "FACILITIES",
    "SENTIMENT",
    "SENTIMENT_CONFIDENCE",
    "SOURCE_LINK"
]

missing_columns = [
    col
    for col in REQUIRED_COLUMNS
    if col not in df.columns
]

if missing_columns:

    st.error(
        "The dataset is missing these required columns: "
        + ", ".join(missing_columns)
    )

    st.stop()


# ============================================================
# 8. PREPARE DATA
# ============================================================

df["SENTIMENT"] = (
    df["SENTIMENT"]
    .str.strip()
    .str.title()
)

df["SENTIMENT_CONFIDENCE"] = pd.to_numeric(
    df["SENTIMENT_CONFIDENCE"],
    errors="coerce"
)

df["FACILITY_LIST"] = df["FACILITIES"].apply(
    split_facilities
)

df["COMMENT_LENGTH"] = (
    df["CLEAN_TEXT"]
    .astype(str)
    .str.len()
)

# Remove records without usable comment text
df = df[
    df["CLEAN_TEXT"].astype(str).str.strip() != ""
].copy()

# Remove any remaining invalid sentiment labels
df = df[
    ~df["SENTIMENT"].str.lower().isin(
        INVALID_VALUES
    )
].copy()

# Exclude blank values from category lists
platform_options = sorted(
    x for x in df["PLATFORM"].unique()
    if x
)

state_options = sorted(
    x for x in df["NEGERI"].unique()
    if x
)

sentiment_options = [
    "Positive",
    "Neutral",
    "Negative"
]

facility_options = sorted({
    facility
    for facilities in df["FACILITY_LIST"]
    for facility in facilities
    if facility
})


# ============================================================
# 9. CHART STYLE
# ============================================================

SENTIMENT_COLORS = {
    "Positive": GREEN,
    "Neutral": ORANGE,
    "Negative": RED
}


def style_chart(fig, height=350):

    fig.update_layout(
        height=height,
        paper_bgcolor=WHITE,
        plot_bgcolor=WHITE,
        font=dict(
            family="Inter",
            size=11,
            color=TEXT
        ),
        margin=dict(
            l=15,
            r=15,
            t=35,
            b=15
        ),
        legend=dict(
            font=dict(
                color=TEXT,
                size=10
            )
        ),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            tickfont=dict(color=TEXT),
            title_font=dict(color=TEXT)
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#E9EFEB",
            zeroline=False,
            tickfont=dict(color=TEXT),
            title_font=dict(color=TEXT)
        )
    )

    return fig


def show_chart(fig, height=350):

    fig = style_chart(fig, height)

    st.plotly_chart(
        fig,
        width="stretch",
        config={"displayModeBar": False}
    )


def section_title(title, description=""):

    st.markdown(
        f"""
        <div class="section-heading">{title}</div>
        <div class="section-description">
            {description}
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# 10. DASHBOARD HEADER
# ============================================================

st.markdown(
    f"""
<div class="dashboard-header">
    <div class="header-brand">
        <div class="header-icon">🕌</div>
        <div class="header-copy">
            <div class="header-label">MOSQUE FACILITY RESEARCH</div>
            <div class="header-title">Mosque Insights</div>
            <div class="header-subtitle">
                A clear view of community feedback and facility sentiment.
            </div>
        </div>
    </div>
    <div class="header-chip">RESEARCH DASHBOARD</div>
</div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 11. SIDEBAR FILTERS
# ============================================================

with st.sidebar:

    st.markdown(
        f"""
        <div style="
            font-size:20px;
            font-weight:800;
            color:{NAVY};
            margin-bottom:5px;
        ">
            🕌 Mosque Insights
        </div>

        <div style="
            color:{MUTED};
            font-size:11px;
            margin-bottom:25px;
        ">
            Research Dashboard
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Data Filters")

    selected_platforms = st.multiselect(
        "Social Media Platform",
        options=platform_options,
        default=platform_options
    )

    selected_states = st.multiselect(
        "State",
        options=state_options,
        default=state_options
    )

    st.divider()

    st.caption(
        f"Total dataset records: {format_number(len(df))}"
    )


# Apply filters

filtered_df = df.copy()

if selected_platforms:

    filtered_df = filtered_df[
        filtered_df["PLATFORM"].isin(
            selected_platforms
        )
    ]

else:

    filtered_df = filtered_df.iloc[0:0]


if selected_states:

    filtered_df = filtered_df[
        filtered_df["NEGERI"].isin(
            selected_states
        )
    ]

else:

    filtered_df = filtered_df.iloc[0:0]

if filtered_df.empty:

    st.info(
        "No comments match the selected filters. "
        "Update the platform or state filters to see results."
    )
    st.stop()


# ============================================================
# 12. HORIZONTAL NAVIGATION
# ============================================================

navigation = [
    "Overview",
    "Sentiment",
    "Facilities",
    "Platforms",
    "Locations",
    "Comments"
]

selected_page = st.radio(
    "Dashboard Navigation",
    navigation,
    horizontal=True,
    label_visibility="collapsed"
)


# ============================================================
# 13. OVERVIEW
# ============================================================

if selected_page == "Overview":

    section_title(
        "Overview",
        "Overall analysis of public opinions on mosque facilities."
    )

    total_comments = len(filtered_df)

    total_platforms = filtered_df[
        "PLATFORM"
    ].nunique()

    total_facilities = sum(
        len(items)
        for items in filtered_df["FACILITY_LIST"]
    )

    positive_count = (
        filtered_df["SENTIMENT"] == "Positive"
    ).sum()

    neutral_count = (
        filtered_df["SENTIMENT"] == "Neutral"
    ).sum()

    negative_count = (
        filtered_df["SENTIMENT"] == "Negative"
    ).sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Comments",
        format_number(total_comments)
    )

    col2.metric(
        "Platforms",
        format_number(total_platforms)
    )

    col3.metric(
        "Facility Mentions",
        format_number(total_facilities)
    )

    col4.metric(
        "Positive Comments",
        format_number(positive_count)
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.markdown("#### Sentiment Distribution")

        sentiment_data = (
            filtered_df["SENTIMENT"]
            .value_counts()
            .reindex(
                sentiment_options,
                fill_value=0
            )
            .reset_index()
        )

        sentiment_data.columns = [
            "Sentiment",
            "Count"
        ]

        fig = px.pie(
            sentiment_data,
            names="Sentiment",
            values="Count",
            hole=0.62,
            color="Sentiment",
            color_discrete_map=SENTIMENT_COLORS
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            textfont=dict(
                color=WHITE,
                size=11
            )
        )

        show_chart(fig, 330)

    with right:

        st.markdown("#### Comments by Platform")

        platform_data = (
            filtered_df["PLATFORM"]
            .value_counts()
            .reset_index()
        )

        platform_data.columns = [
            "Platform",
            "Comments"
        ]

        fig = px.bar(
            platform_data,
            x="Platform",
            y="Comments",
            color_discrete_sequence=[PINK]
        )

        show_chart(fig, 330)

    st.markdown("#### Most Mentioned Facilities")

    facility_data = (
        filtered_df
        .explode("FACILITY_LIST")
    )

    facility_data = facility_data[
        facility_data["FACILITY_LIST"] != ""
    ]

    facility_counts = (
        facility_data["FACILITY_LIST"]
        .value_counts()
        .head(7)
        .reset_index()
    )

    facility_counts.columns = [
        "Facility",
        "Mentions"
    ]

    if not facility_counts.empty:

        fig = px.bar(
            facility_counts.sort_values("Mentions"),
            x="Mentions",
            y="Facility",
            orientation="h",
            color_discrete_sequence=[PINK_DARK]
        )

        show_chart(fig, 330)


# ============================================================
# 14. SENTIMENT ANALYSIS
# ============================================================

elif selected_page == "Sentiment":

    section_title(
        "Sentiment Analysis",
        "Distribution and comparison of public sentiment."
    )

    sentiment_counts = (
        filtered_df["SENTIMENT"]
        .value_counts()
        .reindex(
            sentiment_options,
            fill_value=0
        )
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Positive",
        format_number(sentiment_counts["Positive"])
    )

    col2.metric(
        "Neutral",
        format_number(sentiment_counts["Neutral"])
    )

    col3.metric(
        "Negative",
        format_number(sentiment_counts["Negative"])
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.markdown("#### Sentiment Proportion")

        sentiment_data = (
            sentiment_counts
            .rename_axis("Sentiment")
            .reset_index(name="Count")
        )

        fig = px.pie(
            sentiment_data,
            names="Sentiment",
            values="Count",
            hole=0.55,
            color="Sentiment",
            color_discrete_map=SENTIMENT_COLORS
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            textfont=dict(color=WHITE)
        )

        show_chart(fig)

    with right:

        st.markdown("#### Sentiment Count")

        fig = px.bar(
            sentiment_data,
            x="Sentiment",
            y="Count",
            color="Sentiment",
            color_discrete_map=SENTIMENT_COLORS
        )

        show_chart(fig)

    st.markdown("#### Sentiment by Platform")

    platform_sentiment = (
        filtered_df
        .groupby(
            ["PLATFORM", "SENTIMENT"]
        )
        .size()
        .reset_index(name="Count")
    )

    if not platform_sentiment.empty:

        fig = px.bar(
            platform_sentiment,
            x="PLATFORM",
            y="Count",
            color="SENTIMENT",
            barmode="group",
            color_discrete_map=SENTIMENT_COLORS
        )

        show_chart(fig, 380)

    st.markdown("#### Sentiment Confidence")

    confidence_data = filtered_df[
        filtered_df["SENTIMENT_CONFIDENCE"].notna()
    ]

    if not confidence_data.empty:

        fig = px.histogram(
            confidence_data,
            x="SENTIMENT_CONFIDENCE",
            nbins=20,
            color_discrete_sequence=[PINK]
        )

        fig.update_layout(
            xaxis_title="Confidence Score",
            yaxis_title="Number of Comments"
        )

        show_chart(fig)


# ============================================================
# 15. FACILITY ANALYSIS
# ============================================================

elif selected_page == "Facilities":

    section_title(
        "Facility Analysis",
        "Analysis of mosque facilities mentioned in social media comments."
    )

    facility_df = filtered_df.explode(
        "FACILITY_LIST"
    )

    facility_df = facility_df[
        facility_df["FACILITY_LIST"] != ""
    ].copy()

    if facility_df.empty:

        st.info(
            "No facility mentions match the selected filters. "
            "Try a different platform or state."
        )

    else:

        facility_counts = (
            facility_df["FACILITY_LIST"]
            .value_counts()
            .reset_index()
        )

        facility_counts.columns = [
            "Facility",
            "Mentions"
        ]

        total_mentions = len(facility_df)

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Facility Mentions",
            format_number(total_mentions)
        )

        col2.metric(
            "Facility Categories",
            format_number(
                facility_df["FACILITY_LIST"].nunique()
            )
        )

        st.divider()

        left, right = st.columns(2)

        with left:

            st.markdown("#### Facility Mention Ranking")

            fig = px.bar(
                facility_counts.sort_values("Mentions"),
                x="Mentions",
                y="Facility",
                orientation="h",
                color_discrete_sequence=[PINK_DARK]
            )

            show_chart(fig, 390)

        with right:

            st.markdown("#### Facility Distribution")

            fig = px.pie(
                facility_counts,
                names="Facility",
                values="Mentions",
                hole=0.55
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent"
            )

            show_chart(fig, 390)

        st.markdown("#### Sentiment by Facility")

        facility_sentiment = (
            facility_df
            .groupby(
                ["FACILITY_LIST", "SENTIMENT"]
            )
            .size()
            .reset_index(name="Count")
        )

        fig = px.bar(
            facility_sentiment,
            x="FACILITY_LIST",
            y="Count",
            color="SENTIMENT",
            barmode="group",
            color_discrete_map=SENTIMENT_COLORS
        )

        fig.update_layout(
            xaxis_title="Facility",
            yaxis_title="Number of Comments"
        )

        show_chart(fig, 400)

        st.markdown("#### Facility Summary")

        st.dataframe(
            facility_counts,
            width="stretch",
            hide_index=True
        )


# ============================================================
# 16. PLATFORM ANALYSIS
# ============================================================

elif selected_page == "Platforms":

    section_title(
        "Platform Analysis",
        "Comparison of comments collected from different social media platforms."
    )

    platform_counts = (
        filtered_df["PLATFORM"]
        .value_counts()
        .reset_index()
    )

    platform_counts.columns = [
        "Platform",
        "Comments"
    ]

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Platforms",
        format_number(len(platform_counts))
    )

    col2.metric(
        "Total Comments",
        format_number(len(filtered_df))
    )

    st.divider()

    st.markdown("#### Comment Volume by Platform")

    if not platform_counts.empty:

        fig = px.bar(
            platform_counts,
            x="Platform",
            y="Comments",
            color_discrete_sequence=[PINK]
        )

        show_chart(fig)

    st.markdown("#### Sentiment Comparison by Platform")

    platform_sentiment = (
        filtered_df
        .groupby(
            ["PLATFORM", "SENTIMENT"]
        )
        .size()
        .reset_index(name="Count")
    )

    if not platform_sentiment.empty:

        fig = px.bar(
            platform_sentiment,
            x="PLATFORM",
            y="Count",
            color="SENTIMENT",
            barmode="group",
            color_discrete_map=SENTIMENT_COLORS
        )

        show_chart(fig, 380)

    st.markdown("#### Platform Summary")

    st.dataframe(
        platform_counts,
        width="stretch",
        hide_index=True
    )


# ============================================================
# 17. LOCATION ANALYSIS
# ============================================================

elif selected_page == "Locations":

    section_title(
        "Location Analysis",
        "Distribution of collected comments by state and city."
    )

    state_counts = (
        filtered_df[
            filtered_df["NEGERI"] != ""
        ]["NEGERI"]
        .value_counts()
        .reset_index()
    )

    state_counts.columns = [
        "State",
        "Comments"
    ]

    city_counts = (
        filtered_df[
            filtered_df["BANDAR"] != ""
        ]["BANDAR"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    city_counts.columns = [
        "City",
        "Comments"
    ]

    col1, col2 = st.columns(2)

    col1.metric(
        "States",
        format_number(
            filtered_df[
                filtered_df["NEGERI"] != ""
            ]["NEGERI"].nunique()
        )
    )

    col2.metric(
        "Cities",
        format_number(
            filtered_df[
                filtered_df["BANDAR"] != ""
            ]["BANDAR"].nunique()
        )
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.markdown("#### Comments by State")

        if not state_counts.empty:

            fig = px.bar(
                state_counts.sort_values("Comments"),
                x="Comments",
                y="State",
                orientation="h",
                color_discrete_sequence=[PINK_DARK]
            )

            show_chart(fig, 400)

    with right:

        st.markdown("#### Top 10 Cities")

        if not city_counts.empty:

            fig = px.bar(
                city_counts.sort_values("Comments"),
                x="Comments",
                y="City",
                orientation="h",
                color_discrete_sequence=[PURPLE]
            )

            show_chart(fig, 400)

    st.markdown("#### Location Records")

    location_records = filtered_df[
        ["NEGERI", "BANDAR", "PLATFORM", "CLEAN_TEXT"]
    ].copy()

    location_records.columns = [
        "State",
        "City",
        "Platform",
        "Comment"
    ]

    st.dataframe(
        location_records,
        width="stretch",
        hide_index=True
    )


# ============================================================
# 18. COMMENTS
# ============================================================

elif selected_page == "Comments":

    section_title(
        "Comments Explorer",
        "Search and explore the cleaned social media comments."
    )

    search_text = st.text_input(
        "Search comments",
        placeholder="Enter a keyword to search..."
    )

    col1, col2 = st.columns(2)

    with col1:

        sentiment_filter = st.multiselect(
            "Filter by Sentiment",
            options=sentiment_options,
            default=sentiment_options
        )

    with col2:

        facility_filter = st.multiselect(
            "Filter by Facility",
            options=facility_options
        )

    comments_df = filtered_df.copy()

    if search_text.strip():

        comments_df = comments_df[
            comments_df["CLEAN_TEXT"].str.contains(
                search_text,
                case=False,
                na=False,
                regex=False
            )
        ]

    if sentiment_filter:

        comments_df = comments_df[
            comments_df["SENTIMENT"].isin(
                sentiment_filter
            )
        ]

    else:

        comments_df = comments_df.iloc[0:0]

    if facility_filter:

        comments_df = comments_df[
            comments_df["FACILITY_LIST"].apply(
                lambda items: any(
                    facility in items
                    for facility in facility_filter
                )
            )
        ]

    st.divider()

    st.metric(
        "Matching Comments",
        format_number(len(comments_df))
    )

    display_columns = [
        "POST_ID",
        "PLATFORM",
        "NEGERI",
        "BANDAR",
        "CLEAN_TEXT",
        "FACILITIES",
        "SENTIMENT",
        "SENTIMENT_CONFIDENCE",
        "SOURCE_LINK"
    ]

    display_df = comments_df[
        display_columns
    ].copy()

    display_df.columns = [
        "Post ID",
        "Platform",
        "State",
        "City",
        "Comment",
        "Facilities",
        "Sentiment",
        "Confidence",
        "Source Link"
    ]

    st.dataframe(
        display_df,
        width="stretch",
        hide_index=True,
        column_config={
            "Source Link": st.column_config.LinkColumn(
                "Source Link",
                display_text="Open Source"
            ),
            "Confidence": st.column_config.NumberColumn(
                "Confidence",
                format="%.4f"
            )
        }
    )

    csv_data = comments_df[
        display_columns
    ].to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="Download Filtered Comments CSV",
        data=csv_data,
        file_name="mosque_filtered_comments.csv",
        mime="text/csv"
    )


# ============================================================
# 19. FOOTER
# ============================================================

st.markdown(
    f"""
    <div class="dashboard-footer">
        Mosque Insights | Research Analytics Dashboard
    </div>
    """,
    unsafe_allow_html=True
)
