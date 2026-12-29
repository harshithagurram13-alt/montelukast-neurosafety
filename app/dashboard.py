from pathlib import Path
import html
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ============================================================
# MONTELUKAST NEUROSAFETY — COMPLETE STREAMLIT DASHBOARD
# Place this file at: Montelukast_NeuroSafety/app/dashboard.py
# ============================================================

st.set_page_config(
    page_title="Montelukast NeuroSafety",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------- Theme -------------------------
PETAL = "#FAC7FF"
FOREST = "#073B2F"
BURGUNDY = "#5E202B"
SAGE = "#F0FFDA"
PALE = "#FBF7F8"
WHITE = "#FFFFFF"
MUTED = "#66766F"
BORDER = "#E4D7DA"
CHART_COLORS = [BURGUNDY, FOREST, "#B66A83", "#8DAF9D", "#D6A7D8", "#A9C77D"]

st.markdown(

    """
    <style>
    html, body, [class*="css"], button, input, textarea, select {
        font-family: Helvetica, Arial, sans-serif !important;
    }
    .stApp { background: #F0FFDA; color: #052B22; }
    [data-testid="stHeader"] { background: rgba(240,255,218,.94); }
    [data-testid="stSidebar"] {
        background: #073B2F;
        border-right: 4px solid #5E202B;
    }
    [data-testid="stSidebar"] * {
        color: #F0FFDA !important;
        font-family: Helvetica, Arial, sans-serif !important;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        padding: 5px 0;
        font-weight: 600;
    }
    h1, h2, h3, h4 { color: #052B22 !important; }
    p, li, label, .stMarkdown { color: #173D30; }
    .hero {
        background: linear-gradient(112deg, #5E202B 0%, #743747 52%, #073B2F 100%);
        border-radius: 22px;
        padding: 34px 38px;
        margin: 8px 0 26px 0;
        box-shadow: 0 12px 30px rgba(94,32,43,.16);
        border: 1px solid #5E202B;
    }
    .hero-kicker {
        color: #FAC7FF; font-size: 11px; font-weight: 700;
        letter-spacing: 2.2px; text-transform: uppercase;
    }
    .hero-title {
        color: #F0FFDA !important; font-size: 38px;
        font-weight: 750; letter-spacing: -1px;
        line-height: 1.15; margin: 12px 0 10px 0;
    }
    .hero-copy {
        color: #F0FFDA !important; font-size: 15px;
        line-height: 1.7; max-width: 980px; margin: 0;
    }
    .hero-tag {
        display: inline-block; margin-top: 18px; margin-right: 8px;
        padding: 6px 11px; border-radius: 20px;
        background: rgba(240,255,218,.13); color: #F0FFDA;
        border: 1px solid rgba(240,255,218,.28); font-size: 11px;
    }
    .section-kicker {
        color: #4A1420; font-size: 11px; font-weight: 700;
        letter-spacing: 2px; text-transform: uppercase; margin-bottom: 5px;
    }
    .section-title {
        color: #052B22; font-size: 27px; font-weight: 750;
        letter-spacing: -.5px; margin: 0 0 18px 0;
    }
    .metric-card {
        background: #FFFFFF; border: 1px solid #E4D7DA;
        border-top: 5px solid #5E202B; border-radius: 15px;
        padding: 18px 20px; min-height: 118px;
        box-shadow: 0 5px 17px rgba(7,59,47,.06);
    }
    .metric-label {
        color: #35483F; font-size: 10px; font-weight: 700;
        letter-spacing: 1.2px; text-transform: uppercase;
    }
    .metric-value {
        color: #4A1420; font-size: 32px; font-weight: 750;
        margin-top: 8px; line-height: 1.1;
    }
    .metric-note { color: #35483F; font-size: 11px; margin-top: 7px; }
    .panel {
        background: #FFFFFF; border: 1px solid #E4D7DA;
        border-radius: 16px; padding: 20px 22px;
        box-shadow: 0 5px 17px rgba(7,59,47,.045);
    }
    .panel h3, .panel h4 { color: #4A1420 !important; }
    .panel p { color: #263F35; line-height: 1.65; }
    .stage {
        background: #FFFFFF; border: 1px solid #E4D7DA;
        border-left: 5px solid #5E202B; border-radius: 10px;
        padding: 12px 15px; margin-bottom: 9px;
    }
    .stage-num { color: #4A1420; font-size: 11px; font-weight: 800; }
    .stage-name { color: #052B22; font-weight: 700; }
    .stage-sub { color: #35483F; font-size: 12px; margin-top: 3px; }
    .footer {
        border-top: 1px solid #D6C6CA; margin-top: 38px;
        padding: 18px 0 8px; color: #35483F;
        font-size: 11px; text-align: center; letter-spacing: .4px;
    }
    div[data-testid="stDataFrame"] {
        border: 1px solid #E4D7DA; border-radius: 12px; overflow: hidden;
    }
    div.stButton > button, div.stDownloadButton > button {
        background: #5E202B; color: #F0FFDA;
        border: 1px solid #5E202B; border-radius: 9px; font-weight: 650;
    }
    div.stButton > button:hover, div.stDownloadButton > button:hover {
        background: #073B2F; color: #F0FFDA; border-color: #052B22;
    }
    [data-testid="stMetric"] {
        background: #FFFFFF; border: 1px solid #E4D7DA;
        border-radius: 12px; padding: 12px;
    }
    [data-testid="stAlert"] { border-radius: 12px; }

    .stCaption, [data-testid="stCaptionContainer"] {
        color: #263F35 !important;
    }
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] span {
        color: #173D30;
    }
    [data-testid="stWidgetLabel"] p,
    [data-testid="stSelectbox"] label,
    [data-testid="stTextInput"] label {
        color: #052B22 !important;
        font-weight: 650 !important;
    }
/* FORCE DARK SIDEBAR COLLAPSE ARROW */
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarCollapsedControl"] button,
[data-testid="collapsedControl"] button {
    background-color: #FAC7FF !important;
    border: 2px solid #5E202B !important;
    opacity: 1 !important;
}

[data-testid="stSidebarCollapseButton"] svg *,
[data-testid="stSidebarCollapsedControl"] svg *,
[data-testid="collapsedControl"] svg * {
    stroke: #5E202B !important;
    fill: #5E202B !important;
    color: #5E202B !important;
    opacity: 1 !important;
}

[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebarCollapsedControl"] svg,
[data-testid="collapsedControl"] svg {
    color: #5E202B !important;
    opacity: 1 !important;
}
    </style>
    """,
    unsafe_allow_html=True
)

# ------------------------- Project paths ----------------------
APP_DIR = Path(__file__).resolve().parent
PROJECT_DIR = APP_DIR.parent
RESULTS_DIR = PROJECT_DIR / "results"

# Try expected filenames first, then reasonable alternatives.
RANKED_CANDIDATES = [
    "ranked_montelukast_evidence.csv",
    "ranked_evidence.csv",
    "montelukast_ranked_evidence.csv",
    "final_montelukast_evidence_dataset.csv",
]
RELATIONSHIP_CANDIDATES = [
    "final_extracted_relationships.csv",
    "final_montelukast_evidence_dataset.csv",
    "adr_extracted_sentences.csv",
    "adr_evidence_summary.csv",
]

def locate_csv(candidates):
    for filename in candidates:
        candidate = RESULTS_DIR / filename
        if candidate.exists():
            return candidate
    return None

def safe_read_csv(path):
    if path is None:
        return None
    try:
        df = pd.read_csv(path)
        if "PMID" in df.columns:
            df["PMID"] = df["PMID"].astype("string").str.replace(r"\.0$", "", regex=True)
        return df
    except Exception as exc:
        st.error(f"Could not read `{path.name}`: {exc}")
        return None

def first_existing_column(df, names):
    for name in names:
        if name in df.columns:
            return name
    return None

def ensure_column(df, target, candidates, default="Not available"):
    if target not in df.columns:
        source = first_existing_column(df, candidates)
        if source:
            df[target] = df[source]
        else:
            df[target] = default
    return df

def section_heading(kicker, title, subtitle=None):
    st.markdown(f'<div class="section-kicker">{kicker}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.caption(subtitle)

def metric_card(label, value, note):
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{html.escape(str(label))}</div>'
        f'<div class="metric-value">{html.escape(str(value))}</div>'
        f'<div class="metric-note">{html.escape(str(note))}</div></div>',
        unsafe_allow_html=True
    )


def polish_chart(fig, height=420):
    fig.update_layout(
        height=height,
        paper_bgcolor="#5E202B",
        plot_bgcolor="#5E202B",
        font=dict(
            family="Helvetica, Arial, sans-serif",
            color="#F0FFDA",
            size=12
        ),
        title_font=dict(
            family="Helvetica, Arial, sans-serif",
            color="#FAC7FF",
            size=17
        ),
        margin=dict(l=12, r=18, t=58, b=18),
        legend=dict(
            font=dict(color="#F0FFDA")
        ),
        xaxis=dict(
            gridcolor="#81515A",
            zerolinecolor="#A77B83",
            tickfont=dict(color="#F0FFDA"),
            title_font=dict(color="#FAC7FF")
        ),
        yaxis=dict(
            gridcolor="#81515A",
            zerolinecolor="#A77B83",
            tickfont=dict(color="#F0FFDA"),
            title_font=dict(color="#FAC7FF")
        )
    )
    return fig

# ----------------------- Always render header -----------------
# Keep the supplied illustration in app/assets/microbe_header.png.
HEADER_IMAGE = APP_DIR / "assets" / "microbe_header.png"
if HEADER_IMAGE.exists():
    st.image(str(HEADER_IMAGE), use_container_width=True)
else:
    st.warning(
        "Header illustration not found. Place the supplied image at "
        "`app/assets/microbe_header.png` to display it."
    )

# -------------------------- Load datasets ---------------------
ranked_path = locate_csv(RANKED_CANDIDATES)
relationship_path = locate_csv(RELATIONSHIP_CANDIDATES)

ranked_df = safe_read_csv(ranked_path)
relationships_df = safe_read_csv(relationship_path)

# If only one compatible dataset exists, use it for both views.
if ranked_df is None and relationships_df is not None:
    ranked_df = relationships_df.copy()
if relationships_df is None and ranked_df is not None:
    relationships_df = ranked_df.copy()

if ranked_df is None or relationships_df is None:
    st.error("The dashboard code is running, but it cannot find the required result CSV files.")
    st.markdown("### Check your project folder")
    st.code(
        "Montelukast_NeuroSafety/\n"
        "├── app/\n"
        "│   └── dashboard.py\n"
        "└── results/\n"
        "    ├── ranked_montelukast_evidence.csv\n"
        "    └── final_extracted_relationships.csv"
    )
    st.write("Dashboard is looking inside this folder:")
    st.code(str(RESULTS_DIR))
    st.write("CSV files currently found in `results`:")
    if RESULTS_DIR.exists():
        found = sorted(p.name for p in RESULTS_DIR.glob("*.csv"))
        st.write(found if found else "No CSV files found.")
    else:
        st.warning("The `results` folder does not exist at the expected project location.")
    st.info(
        "Do not close this page. Check that your CSV files are inside the project's "
        "`results` folder, then rerun Streamlit."
    )
    st.stop()

# Normalize common column-name variations so the dashboard can still render.
ranked_df = ensure_column(ranked_df, "ADR_Standardized",
                          ["ADR", "ADR_Category", "Standardized_ADR"])
ranked_df = ensure_column(ranked_df, "Evidence_Priority_Score",
                          ["Priority_Score", "Evidence_Score"], 0)
ranked_df = ensure_column(ranked_df, "Clean_Evidence_Class",
                          ["Final_Evidence_Class", "Evidence_Class", "Study_Evidence_Direction"])
ranked_df = ensure_column(ranked_df, "Study_Type",
                          ["Study_Design", "StudyType"])
ranked_df = ensure_column(ranked_df, "Effect_Estimates",
                          ["Effect_Estimate", "Statistical_Estimate"])
ranked_df = ensure_column(ranked_df, "Confidence_Intervals",
                          ["Confidence_Interval", "CI"])
ranked_df = ensure_column(ranked_df, "PMID", ["PubMed_ID", "pmid"])
ranked_df["Evidence_Priority_Score"] = pd.to_numeric(
    ranked_df["Evidence_Priority_Score"], errors="coerce"
).fillna(0)

relationships_df = ensure_column(relationships_df, "ADR_Standardized",
                                 ["ADR", "ADR_Category", "Standardized_ADR"])
relationships_df = ensure_column(relationships_df, "Sentence",
                                 ["Evidence_Sentence", "Text", "Abstract_Sentence"])
relationships_df = ensure_column(relationships_df, "Title",
                                 ["Study_Title", "Article_Title"])
relationships_df = ensure_column(relationships_df, "Evidence_Status",
                                 ["Final_Evidence_Class", "Evidence_Class"])
relationships_df = ensure_column(relationships_df, "PMID", ["PubMed_ID", "pmid"])
relationships_df = ensure_column(relationships_df, "Study_Type", ["Study_Design", "StudyType"])
relationships_df = ensure_column(relationships_df, "Evidence_Scope", ["Scope"])
relationships_df = ensure_column(relationships_df, "Extraction_Method", ["Method"])
relationships_df = ensure_column(relationships_df, "Final_Evidence_Class",
                                 ["Clean_Evidence_Class", "Evidence_Class"])

for df in (ranked_df, relationships_df):
    df["ADR_Standardized"] = df["ADR_Standardized"].fillna("Unclassified").astype(str)

# ----------------------------- Sidebar ------------------------
with st.sidebar:
    st.markdown("# NeuroSafety")
    st.caption("PHARMACOVIGILANCE INTELLIGENCE")
    st.markdown("---")
    page = st.radio(
        "EXPLORE DASHBOARD",
        ["Overview", "ADR Landscape", "Evidence Intelligence",
         "Priority Rankings", "Study Explorer"]
    )
    st.markdown("---")
    st.markdown("### PROJECT")
    st.caption("Drug: Montelukast / Singulair")
    st.caption("Outcome: Neuropsychiatric adverse reactions")
    st.markdown("---")
    st.caption("CB4020 | AI in Pharmacovigilance")
    st.caption("Research analysis · Not clinical advice")

# ------------------------------ Overview ----------------------
if page == "Overview":
    st.markdown(
        """
        <div class="hero">
          <div class="hero-kicker">CB4020 · AI IN PHARMACOVIGILANCE · LITERATURE INTELLIGENCE</div>
          <div class="hero-title">Montelukast NeuroSafety</div>
          <p class="hero-copy">
            An NLP-driven exploration of neuropsychiatric adverse drug reactions
            associated with Montelukast. Navigate extracted drug–ADR relationships,
            evidence classifications, study-level findings and transparent evidence prioritization.
          </p>
          <span class="hero-tag">PUBMED LITERATURE MINING</span>
          <span class="hero-tag">NLP-BASED EXTRACTION</span>
          <span class="hero-tag">EVIDENCE PRIORITIZATION</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    section_heading("01 / PROJECT SNAPSHOT", "Research at a glance",
                    "A summary of the literature records currently loaded into the dashboard.")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric_card("Unique studies", ranked_df["PMID"].nunique(), "PubMed IDs in ranked evidence")
    with c2:
        metric_card("Study–ADR pairs", len(ranked_df), "Grouped evidence records")
    with c3:
        metric_card("Extracted relationships", len(relationships_df), "NLP relationship records")
    with c4:
        metric_card("ADR categories", ranked_df["ADR_Standardized"].nunique(), "Standardized outcomes")


    st.write("")
    left, right = st.columns([1.05, .95])
    with left:
        st.markdown(
            """
            <div class="panel">
              <h3>Research objective</h3>
              <p><b>Can an NLP-based system identify, classify and prioritize evidence</b>
              of neuropsychiatric adverse effects associated with Montelukast?</p>
              <p>The workflow combines PubMed literature retrieval, relevance screening,
              rule-based drug–ADR extraction, sentence-level evidence classification
              and a transparent evidence-prioritization framework.</p>
              <p><b>Interpretation:</b> literature associations and pharmacovigilance
              signals do not establish causality.</p>
            </div>
            """, unsafe_allow_html=True
        )
    with right:
        st.markdown("### Analytical workflow")
        stages = [
            ("01", "PubMed retrieval", "Collect relevant biomedical abstracts"),
            ("02", "Literature screening", "Identify primary and supporting evidence"),
            ("03", "NLP extraction", "Detect drug–ADR relationships in sentences"),
            ("04", "Evidence classification", "Classify direction and context"),
            ("05", "Prioritization", "Rank records for further review")
        ]
        for num, name, desc in stages:
            st.markdown(
                f'<div class="stage"><span class="stage-num">{num}</span>'
                f' &nbsp; <span class="stage-name">{name}</span>'
                f'<div class="stage-sub">{desc}</div></div>',
                unsafe_allow_html=True
            )

    st.markdown("### Evidence snapshot")
    if "Clean_Evidence_Class" in ranked_df.columns:
        counts = ranked_df["Clean_Evidence_Class"].fillna("Unclassified").value_counts()
        fig = px.bar(
            counts.rename_axis("Evidence class").reset_index(name="Study–ADR pairs"),
            x="Study–ADR pairs", y="Evidence class", orientation="h",
            color="Evidence class", color_discrete_sequence=CHART_COLORS,
            title="Distribution of evidence classifications"
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(polish_chart(fig, 360), use_container_width=True)

    st.warning(
        "Evidence priority is a heuristic literature-review score. It is not a measure "
        "of clinical risk, incidence, severity or probability, and it does not prove causality."
    )

# --------------------------- ADR Landscape --------------------
elif page == "ADR Landscape":
    section_heading("02 / OUTCOME EXPLORATION", "Neuropsychiatric ADR landscape",
                    "Explore the adverse-reaction categories identified by the extraction pipeline.")
    adr_counts = (
        relationships_df["ADR_Standardized"].value_counts()
        .rename_axis("ADR category").reset_index(name="Extracted relationships")
    )
    left, right = st.columns([1.1, .9])
    with left:
        fig = px.bar(
            adr_counts.sort_values("Extracted relationships"),
            x="Extracted relationships", y="ADR category", orientation="h",
            color="Extracted relationships",
            color_continuous_scale=[SAGE, PETAL, "#B66A83", BURGUNDY],
            text="Extracted relationships", title="Extracted relationships by ADR"
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(polish_chart(fig, 480), use_container_width=True)
    with right:
        fig = px.pie(
            adr_counts, names="ADR category", values="Extracted relationships",
            hole=.58, color_discrete_sequence=CHART_COLORS,
            title="Composition of extracted ADR categories"
        )
        fig.update_traces(textposition="inside", textinfo="percent")
        st.plotly_chart(polish_chart(fig, 480), use_container_width=True)

    st.caption(
        "These are extracted literature relationships, not patient counts, incidence "
        "rates or prevalence estimates."
    )
    st.markdown("### Inspect individual extracted records")
    selected_adr = st.selectbox(
        "Choose an ADR category",
        sorted(relationships_df["ADR_Standardized"].dropna().unique())
    )
    subset = relationships_df[
        relationships_df["ADR_Standardized"] == selected_adr
    ].copy()
    st.metric("Records for selected ADR", len(subset))
    cols = [c for c in ["PMID", "Title", "Sentence", "Evidence_Status",
                        "Final_Evidence_Class", "Extraction_Method"] if c in subset.columns]
    st.dataframe(subset[cols], use_container_width=True, hide_index=True)

# ------------------------ Evidence Intelligence ----------------
elif page == "Evidence Intelligence":
    section_heading("03 / EVIDENCE INTERPRETATION", "Evidence intelligence",
                    "Compare how the included study–ADR records were classified.")
    evidence_col = (
        "Evidence_Consistency" if "Evidence_Consistency" in ranked_df.columns
        else "Clean_Evidence_Class"
    )
    evidence_counts = (
        ranked_df[evidence_col].fillna("Unclassified").value_counts()
        .rename_axis("Evidence class").reset_index(name="Study–ADR pairs")
    )
    left, right = st.columns(2)
    with left:
        fig = px.pie(
            evidence_counts, names="Evidence class", values="Study–ADR pairs",
            hole=.56, color_discrete_sequence=CHART_COLORS,
            title="Evidence classification distribution"
        )
        fig.update_traces(textposition="inside", textinfo="percent")
        st.plotly_chart(polish_chart(fig, 420), use_container_width=True)
    with right:
        fig = px.bar(
            evidence_counts.sort_values("Study–ADR pairs"),
            x="Study–ADR pairs", y="Evidence class", orientation="h",
            color="Evidence class", color_discrete_sequence=CHART_COLORS,
            title="Study–ADR pairs by evidence class"
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(polish_chart(fig, 420), use_container_width=True)

    st.markdown("### ADR versus evidence classification")
    heat = pd.crosstab(ranked_df["ADR_Standardized"],
                       ranked_df[evidence_col].fillna("Unclassified"))
    if not heat.empty:
        fig = px.imshow(
            heat, text_auto=True, aspect="auto",
            color_continuous_scale=[SAGE, PETAL, "#B66A83", BURGUNDY],
            title="Evidence classification across ADR categories"
        )
        st.plotly_chart(polish_chart(fig, 500), use_container_width=True)

    st.markdown("### How to interpret the classes")
    descriptions = [
        ("Positive association language", "The study reports a finding consistent with an increased association. This does not alone establish causality."),
        ("No significant association", "The study did not find a statistically significant association in its analysis."),
        ("Uncertain association – Review", "The wording or evidence requires careful interpretation."),
        ("Pharmacovigilance reporting – Review", "The study describes adverse-event reports or reporting patterns; reports are not incidence."),
        ("Case report evidence – Review", "An individual clinical case provides limited evidence and cannot establish population-level risk."),
        ("Mixed findings", "Positive, null or uncertain findings coexist and should be considered together.")
    ]
    for name, desc in descriptions:
        st.markdown(f"- **{name}:** {desc}")

# --------------------------- Priority Rankings -----------------
elif page == "Priority Rankings":
    section_heading("04 / EVIDENCE PRIORITIZATION", "Evidence priority rankings",
                    "Ranked study–ADR records to guide literature review, not clinical decision-making.")
    st.info(
        "The priority score is a heuristic. A higher score means a record was prioritized "
        "by the project's scoring framework; it does not mean the ADR is more severe or more likely."
    )
    adr_values = sorted(ranked_df["ADR_Standardized"].dropna().unique())
    chosen = st.selectbox("Filter by ADR category", ["All"] + adr_values)
    filtered = ranked_df.copy()
    if chosen != "All":
        filtered = filtered[filtered["ADR_Standardized"] == chosen]
    filtered = filtered.sort_values("Evidence_Priority_Score", ascending=False)

    if not filtered.empty:
        top = filtered.head(15).copy()
        color_col = "Clean_Evidence_Class" if "Clean_Evidence_Class" in top.columns else None
        fig = px.bar(
            top.sort_values("Evidence_Priority_Score"),
            x="Evidence_Priority_Score", y="ADR_Standardized",
            color=color_col, orientation="h",
            hover_data=[c for c in ["PMID", "Study_Type", "Effect_Estimates",
                                    "Confidence_Intervals"] if c in top.columns],
            title="Highest-priority study–ADR records",
            color_discrete_sequence=CHART_COLORS
        )
        st.plotly_chart(polish_chart(fig, 520), use_container_width=True)

        if {"Statistical_Support_Score", "Specificity_Score"}.issubset(filtered.columns):
            fig = px.scatter(
                filtered, x="Statistical_Support_Score",
                y="Evidence_Priority_Score", size="Specificity_Score",
                color=color_col, hover_data=[c for c in ["PMID", "Study_Type"] if c in filtered.columns],
                title="Statistical support versus overall priority",
                color_discrete_sequence=CHART_COLORS
            )
            st.plotly_chart(polish_chart(fig, 410), use_container_width=True)

    st.markdown("### Complete ranked evidence table")
    display_cols = [c for c in [
        "Evidence_Rank", "PMID", "ADR_Standardized", "Study_Type",
        "Clean_Evidence_Class", "Evidence_Consistency", "Effect_Estimates",
        "Confidence_Intervals", "Evidence_Priority_Score"
    ] if c in filtered.columns]
    st.dataframe(filtered[display_cols], use_container_width=True, hide_index=True)
    st.download_button(
        "Download ranked evidence as CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="montelukast_ranked_evidence.csv",
        mime="text/csv"
    )

# ----------------------------- Study Explorer -----------------
elif page == "Study Explorer":
    section_heading("05 / LITERATURE EXPLORER", "Explore the original evidence",
                    "Search a PubMed record and inspect the extracted evidence sentences.")
    search = st.text_input("Search by PubMed ID or article title",
                           placeholder="Enter a PMID or a title keyword")
    study_data = relationships_df.copy()
    if search.strip():
        mask = (
            study_data["PMID"].astype(str).str.contains(search.strip(), case=False, na=False)
            | study_data["Title"].astype(str).str.contains(search.strip(), case=False, na=False)
        )
        study_data = study_data[mask]

    pmids = sorted(study_data["PMID"].dropna().astype(str).unique())
    if not pmids:
        st.warning("No matching studies found. Try another PMID or title keyword.")
    else:
        selected_pmid = st.selectbox("Select a PubMed study", pmids)
        selected = study_data[study_data["PMID"].astype(str) == selected_pmid]
        first = selected.iloc[0]
        title = first.get("Title", "Title not available")
        st.markdown(f"### {title}")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown(
                f'<div class="panel"><h4>Study design</h4><p>{html.escape(str(first.get("Study_Type", "Not available")))}</p></div>',
                unsafe_allow_html=True
            )
        with c2:
            st.markdown(
                f'<div class="panel"><h4>Evidence scope</h4><p>{html.escape(str(first.get("Evidence_Scope", "Not available")))}</p></div>',
                unsafe_allow_html=True
            )
        st.markdown("### Extracted drug–ADR relationships")
        for _, record in selected.iterrows():
            adr = record.get("ADR_Standardized", "Unknown ADR")
            status = record.get("Evidence_Status", "Not classified")
            with st.expander(f"{adr} | {status}"):
                st.markdown("**Extracted evidence sentence**")
                st.write(record.get("Sentence", "Not available"))
                st.markdown("**Final evidence classification**")
                st.write(record.get("Final_Evidence_Class", "Not classified"))
                st.markdown("**Extraction method**")
                st.write(record.get("Extraction_Method", "Not available"))
        st.link_button(
            "Open original PubMed record",
            f"https://pubmed.ncbi.nlm.nih.gov/{selected_pmid}/"
        )

# ------------------------------- Footer -----------------------
st.markdown(
    """
    <div class="footer">
      MONTELUKAST NEUROSAFETY · CB4020<br>
      AI IN PHARMACOVIGILANCE · NLP-BASED LITERATURE ANALYSIS<br><br>
      Research interpretation only · Not a clinical decision-support system
    </div>
    """,
    unsafe_allow_html=True
)
