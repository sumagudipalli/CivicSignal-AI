import streamlit as st
import pandas as pd
import plotly.express as px

from database import get_connection, create_table
from opinion_analyzer import (
    cluster_opinions,
    find_duplicate_opinions
)
from opinion_analyzer import (
    cluster_opinions,
    find_duplicate_opinions
)
from ai_summarizer import generate_opinion_summary
from opinion_analyzer import rank_opinion_groups
from speech_to_text import convert_speech_to_text


# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="CivicSignal AI",
    page_icon="🏛️",
    layout="wide"
)

create_table()

# Add a review-status field to existing databases without deleting old records.
connection = get_connection()
cursor = connection.cursor()
cursor.execute("PRAGMA table_info(opinions)")
existing_columns = [row[1] for row in cursor.fetchall()]
if "review_status" not in existing_columns:
    cursor.execute(
        "ALTER TABLE opinions ADD COLUMN review_status TEXT DEFAULT 'Pending'"
    )
connection.commit()
connection.close()


# Lightweight bilingual sentiment estimate. This is a keyword heuristic,
# not a trained sentiment model; mixed or unfamiliar wording is marked Neutral.
def classify_sentiment(text):
    text = str(text).lower()

    positive_terms = [
        "good", "great", "excellent", "improved", "improvement", "helpful",
        "safe", "clean", "better", "satisfied", "ధన్యవాదాలు", "బాగుంది",
        "మంచిది", "అద్భుతం", "మెరుగైంది", "సంతోషం"
    ]
    negative_terms = [
        "bad", "poor", "problem", "issue", "unsafe", "dirty", "worse",
        "insufficient", "not available", "not enough", "ప్రమాదం", "చెత్త",
        "సమస్య", "బాగాలేదు", "లేవు", "కావాలి", "ఇబ్బంది"
    ]

    positive_score = sum(1 for term in positive_terms if term in text)
    negative_score = sum(1 for term in negative_terms if term in text)

    if positive_score > negative_score:
        return "Positive"
    if negative_score > positive_score:
        return "Negative"
    return "Neutral"


# -----------------------------
# CIVICSIGNAL AI - LIGHT THEME
# -----------------------------

st.markdown("""
<style>
.stApp {
    background: #F0F6FA !important;
    color: #183153 !important;
}
[data-testid="stAppViewContainer"] {
    background: #F0F6FA !important;
}
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}
[data-testid="stHeader"] {
    background: #F0F6FA !important;
}
h1 {
    color: #075985 !important;
    font-weight: 800 !important;
}
h2, h3 {
    color: #087F8C !important;
    font-weight: 700 !important;
}
p, label, span, .stMarkdown {
    color: #183153;
}
.stTextArea textarea, .stTextInput input {
    background-color: #FFFFFF !important;
    color: #183153 !important;
    border: 1px solid #B8CCD8 !important;
    border-radius: 10px !important;
}
[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #183153 !important;
    border-color: #B8CCD8 !important;
}
.stButton button, .stFormSubmitButton button {
    background-color: #087F8C !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    padding: 0.6rem 1rem !important;
}
.stButton button:hover, .stFormSubmitButton button:hover {
    background-color: #075985 !important;
    color: #FFFFFF !important;
}
[data-testid="stForm"] {
    background-color: #FFFFFF !important;
    padding: 22px !important;
    border: 1px solid #D6E4EC !important;
    border-radius: 14px !important;
}
[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
    border-radius: 10px !important;
}
[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #D6E4EC !important;
    border-radius: 10px !important;
}
hr {
    border-color: #D0E0E9 !important;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# APPLICATION HEADER
# -----------------------------

st.title("🏛️ CivicSignal AI")

st.subheader(
    "Intelligent Multilingual Public Opinion Analysis System"
)

st.write(
    "Share your ideas and suggestions to help improve "
    "public facilities and community development."
)

st.divider()


# -----------------------------
# PUBLIC OPINION DASHBOARD
# -----------------------------

st.header("📊 Public Opinion Dashboard")

connection = get_connection()

dashboard_df = pd.read_sql_query(
    """
    SELECT category, COUNT(*) AS total
    FROM opinions
    WHERE consent = 1
    GROUP BY category
    """,
    connection
)

total_df = pd.read_sql_query(
    """
    SELECT COUNT(*) AS total
    FROM opinions
    WHERE consent = 1
    """,
    connection
)

connection.close()

total_opinions = int(total_df.iloc[0]["total"])

st.metric(
    label="Total Public Opinions",
    value=total_opinions
)

if not dashboard_df.empty:
    fig = px.bar(
        dashboard_df,
        x="category",
        y="total",
        title="Category-wise Public Opinions",
        labels={
            "category": "Opinion Category",
            "total": "Number of Opinions"
        },
        color="category",
        text="total"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#183153",
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
else:
    st.info("No public opinions have been submitted yet.")


# -----------------------------
# LOCATION-WISE OPINION ANALYSIS
# -----------------------------

st.divider()

st.subheader("📍 Location-wise Public Opinion Analysis")

connection = get_connection()

location_df = pd.read_sql_query(
    """
    SELECT location, COUNT(*) AS total
    FROM opinions
    WHERE consent = 1
      AND location IS NOT NULL
      AND TRIM(location) != ''
    GROUP BY location
    ORDER BY total DESC
    """,
    connection
)

connection.close()

if not location_df.empty:
    location_chart = px.bar(
        location_df,
        x="location",
        y="total",
        title="Public Opinions by Area",
        labels={
            "location": "Area",
            "total": "Number of Opinions"
        },
        color="total",
        text="total",
        color_continuous_scale="Teal"
    )

    location_chart.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#183153"
    )

    st.plotly_chart(
        location_chart,
        use_container_width=True
    )
else:
    st.info(
        "No location information available yet. "
        "Submit opinions with an area name to view this chart."
    )


# -----------------------------
# LANGUAGE-WISE OPINION ANALYSIS
# -----------------------------

st.divider()

st.subheader("🌐 Language-wise Public Opinion Analysis")

connection = get_connection()

language_df = pd.read_sql_query(
    """
    SELECT language, COUNT(*) AS total
    FROM opinions
    WHERE consent = 1
    GROUP BY language
    """,
    connection
)

connection.close()

if not language_df.empty:
    language_chart = px.pie(
        language_df,
        names="language",
        values="total",
        title="Public Opinions by Language",
        hole=0.45
    )

    language_chart.update_layout(
        paper_bgcolor="white",
        font_color="#183153"
    )

    st.plotly_chart(
        language_chart,
        use_container_width=True
    )
else:
    st.info("No language data available yet.")


# -----------------------------
# SENTIMENT AND PUBLIC OPINION TRENDS
# -----------------------------

st.divider()
st.subheader("😊 Public Sentiment Overview")

connection = get_connection()
sentiment_source_df = pd.read_sql_query(
    """
    SELECT opinion_text, created_at
    FROM opinions
    WHERE consent = 1
    """,
    connection
)
connection.close()

if not sentiment_source_df.empty:
    sentiment_source_df["Sentiment"] = sentiment_source_df["opinion_text"].apply(
        classify_sentiment
    )
    sentiment_counts = (
        sentiment_source_df["Sentiment"]
        .value_counts()
        .reindex(["Positive", "Neutral", "Negative"], fill_value=0)
        .rename_axis("Sentiment")
        .reset_index(name="Opinions")
    )

    sentiment_chart = px.bar(
        sentiment_counts,
        x="Sentiment",
        y="Opinions",
        color="Sentiment",
        text="Opinions",
        title="Estimated Sentiment of Public Opinions",
        color_discrete_map={
            "Positive": "#2E8B57",
            "Neutral": "#7A8793",
            "Negative": "#D95D5D"
        }
    )
    sentiment_chart.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#183153",
        showlegend=False
    )
    st.plotly_chart(sentiment_chart, use_container_width=True)
    st.caption(
        "Sentiment is estimated using bilingual keyword rules. "
        "It is a basic indicator, not a reliable understanding of every sentence."
    )
else:
    st.info("Submit public opinions to view the sentiment overview.")

st.divider()

st.divider()
st.subheader("📈 Public Opinion Trend Analysis")

if not sentiment_source_df.empty:

    trend_df = sentiment_source_df.copy()

    trend_df["created_at"] = pd.to_datetime(
        trend_df["created_at"],
        errors="coerce",
        utc=True
    ).dt.tz_convert("Asia/Kolkata")

    trend_df = trend_df.dropna(subset=["created_at"])
    trend_df = trend_df.sort_values("created_at")

    if not trend_df.empty:

        unique_dates = trend_df["created_at"].dt.date.nunique()

        if unique_dates == 1:

            trend_df["Time"] = (
                trend_df["created_at"].dt.floor("h")
            )

            trend_data = (
                trend_df.groupby("Time")
                .size()
                .reset_index(name="Opinions")
                .sort_values("Time")
            )

            chart_title = "Hourly Public Opinion Submissions"

            x_axis_title = "Time (IST)"

        else:

            trend_df["Date"] = trend_df["created_at"].dt.date

            trend_data = (
                trend_df.groupby("Date")
                .size()
                .reset_index(name="Opinions")
                .sort_values("Date")
            )

            chart_title = "Daily Public Opinion Submissions"

            x_axis_title = "Date"

        trend_chart = px.line(
            trend_data,
            x="Time" if unique_dates == 1 else "Date",
            y="Opinions",
            markers=True,
            text="Opinions",
            title=chart_title
        )

        trend_chart.update_traces(
            mode="lines+markers+text",
            textposition="top center"
        )

        trend_chart.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#183153",
            xaxis_title=x_axis_title,
            yaxis_title="Number of Opinions"
        )

        st.plotly_chart(
            trend_chart,
            use_container_width=True
        )

    else:
        st.info("No valid submission dates are available.")

else:
    st.info("Submit public opinions to view submission trends.")


# -----------------------------
# OPINION SUBMISSION FORM
# -----------------------------



st.header("Share Your Opinion")

language = st.selectbox(
    "Select your language",
    ["English", "Telugu"],
    key="opinion_language"
)

if st.button("🎤 Record Opinion", use_container_width=True):

    speech_language = (
        "en-IN" if language == "English" else "te-IN"
    )

    with st.spinner("Listening... Speak now."):

        recognized_text = convert_speech_to_text(
            speech_language
        )

    if recognized_text and not recognized_text.startswith(
        ("No speech", "Could not", "Speech recognition", "Microphone error")
    ):
        st.session_state["recognized_opinion"] = recognized_text
        st.success("Speech converted into text successfully!")
    else:
        st.warning(recognized_text)

with st.form("opinion_form"):

    opinion = st.text_area(
        "Enter your opinion",
        value=st.session_state.get("recognized_opinion", ""),
        placeholder="Example: We need better public transport in our area."
    )

    category = st.selectbox(
        "Select the topic",
        [
            "Transportation",
            "Education",
            "Healthcare",
            "Public Safety",
            "Public Parks",
            "Infrastructure",
            "Other"
        ]
    )

    location = st.text_input(
        "Area or neighbourhood (optional)",
        placeholder="Enter your area name"
    )

    consent = st.checkbox(
        "I agree to submit this opinion for public-interest analysis."
    )

    submit = st.form_submit_button(
        "Submit Opinion",
        use_container_width=True
    )

    if submit:
        if not opinion.strip():
            st.warning("Please enter your opinion.")

        elif not consent:
            st.warning("Please provide consent before submitting.")

        else:
            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO opinions
                (opinion_text, language, category, location, consent)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    opinion.strip(),
                    language,
                    category,
                    location.strip(),
                    1
                )
            )

            connection.commit()
            connection.close()

            st.session_state.pop("recognized_opinion", None)

            st.success(
                "Your opinion has been submitted successfully!"
            )

            st.info(
                "Thank you for participating in CivicSignal AI."
            )


# -----------------------------
# AI PUBLIC OPINION ANALYSIS
# -----------------------------

st.divider()

st.header("🤖 AI Public Opinion Intelligence")
if st.button("Analyze Public Opinions"):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT opinion_text, language, category, location
        FROM opinions
        WHERE consent = 1
        """
    )

    records = cursor.fetchall()
    connection.close()

    if len(records) < 2:
        st.warning(
            "Please submit at least two opinions before analysis."
        )

    else:
        # Create the lists used by the AI analysis functions.
        opinions = [record[0] for record in records]
        languages = [record[1] for record in records]
        categories = [record[2] for record in records]

        with st.spinner("AI is analyzing public opinions..."):

            try:
                # Category-based semantic clustering
                labels = cluster_opinions(
                    opinions,
                    categories
                )

                # Prepare analysis results
                results = []

                for index, record in enumerate(records):
                    results.append({
                        "Opinion": record[0],
                        "Language": record[1],
                        "Category": record[2],
                        "Location": record[3] or "Not provided",
                        "Sentiment": classify_sentiment(record[0]),
                        "AI Group": (
                            f"Group {labels[index] + 1}"
                            if labels[index] != -1
                            else "Unclassified"
                        )
                    })

                # Display analysis results
                st.success("AI analysis completed!")

                st.subheader("Analysis Results")

                st.dataframe(
                    results,
                    use_container_width=True
                )

                # Download analysis report
                st.subheader("📥 Download Public Opinion Report")

                report_df = pd.DataFrame(results)

                csv_data = report_df.to_csv(
                    index=False
                ).encode("utf-8-sig")

                st.download_button(
                    label="Download Analysis Report",
                    data=csv_data,
                    file_name="CivicSignal_Public_Opinion_Report.csv",
                    mime="text/csv",
                    use_container_width=True
                )

                # Display discovered opinion groups
                groups = sorted(set(labels) - {-1})

                st.subheader("Discovered Opinion Groups")

                if groups:
                    for group in groups:
                        group_opinions = [
                            opinions[i]
                            for i in range(len(opinions))
                            if labels[i] == group
                        ]

                        with st.expander(
                            f"Group {group + 1} ({len(group_opinions)} opinions)"
                        ):
                            st.write("### Citizens' Opinions")

                            for item in group_opinions:
                                st.write("•", item)

                            st.divider()

                            st.write("### 🤖 AI-Generated Summary")

                            try:
                                with st.spinner("Generating AI summary..."):
                                    summary = generate_opinion_summary(
                                        group_opinions
                                    )

                                st.success("Summary generated successfully!")
                                st.write(summary)

                            except Exception as error:
                                st.warning(
                                    f"Could not generate summary: {error}"
                                )
                else:
                    st.info(
                        "No similar opinion groups were discovered yet. "
                        "More feedback may help identify common topics."
                    )

                # Display public concern ranking
                st.divider()

                st.subheader("🏆 Public Concern Ranking")

                ranked_groups = rank_opinion_groups(labels)

                if ranked_groups:
                    for position, (group, count) in enumerate(
                        ranked_groups, start=1
                    ):
                        st.write(
                            f"{position}. Opinion Group {group + 1}: "
                            f"{count} opinions"
                        )
                else:
                    st.info(
                        "No opinion groups available for ranking yet."
                    )

                # Display unclassified opinions
                noise_count = labels.count(-1)

                st.info(
                    f"Unclassified opinions: {noise_count}"
                )

                # Duplicate opinion detection
                st.divider()

                st.subheader("🔍 Duplicate Opinion Detection")

                duplicates = find_duplicate_opinions(
                    opinions,
                    categories,
                    threshold=0.90
                )

                if duplicates:
                    st.warning(
                        f"Found {len(duplicates)} potentially similar opinion pairs."
                    )

                    st.dataframe(
                        duplicates,
                        use_container_width=True
                    )
                else:
                    st.success(
                        "No potentially duplicate opinions detected."
                    )

            except Exception as error:
                st.error(
                    f"Analysis error: {error}"
                )


# -----------------------------
# DELETE PUBLIC OPINIONS
# -----------------------------

st.divider()

st.header("Manage Submitted Opinions")

connection = get_connection()

opinions_df = pd.read_sql_query(
    """
    SELECT id, opinion_text, category, location, created_at, review_status
    FROM opinions
    ORDER BY id DESC
    """,
    connection
)
opinions_df["created_at"] = (
    pd.to_datetime(
        opinions_df["created_at"],
        errors="coerce",
        utc=True
    )
    .dt.tz_convert("Asia/Kolkata")
    .dt.strftime("%Y-%m-%d %H:%M:%S")
)

connection.close()

if opinions_df.empty:
    st.info("No opinions are available to delete.")

else:
    st.dataframe(
        opinions_df,
        use_container_width=True
    )

    st.subheader("🏛️ Government Review Dashboard")
    st.write(
        "Authorized reviewers can track each submitted concern. "
        "Changing a status records workflow progress; it does not mean "
        "the issue has been independently verified or resolved."
    )

    opinion_ids = opinions_df["id"].tolist()
    review_id = st.selectbox(
        "Select an opinion to update its review status",
        opinion_ids,
        key="review_opinion_id"
    )
    current_status_row = opinions_df.loc[
        opinions_df["id"] == review_id, "review_status"
    ]
    current_status = (
        current_status_row.iloc[0]
        if not current_status_row.empty and pd.notna(current_status_row.iloc[0])
        else "Pending"
    )
    status_options = ["Pending", "Under Review", "Resolved"]
    selected_status = st.selectbox(
        "Review status",
        status_options,
        index=(status_options.index(current_status)
               if current_status in status_options else 0),
        key="review_status_choice"
    )

    if st.button("Update Review Status"):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE opinions SET review_status = ? WHERE id = ?",
            (selected_status, review_id)
        )
        connection.commit()
        connection.close()
        st.success("Review status updated successfully.")
        st.rerun()

    selected_id = st.selectbox(
        "Select opinion ID to delete",
        opinion_ids
    )

    if st.button("Delete Selected Opinion"):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM opinions WHERE id = ?",
            (selected_id,)
        )

        connection.commit()
        connection.close()

        st.success("Selected opinion deleted successfully!")
        st.rerun()

    st.divider()

    if st.button("Delete All Opinions"):
        st.session_state["confirm_delete_all"] = True

    if st.session_state.get("confirm_delete_all", False):
        st.warning(
            "Are you sure? This will permanently delete all submitted opinions."
        )

        if st.button("Confirm Delete All"):
            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute("DELETE FROM opinions")

            connection.commit()
            connection.close()

            st.session_state["confirm_delete_all"] = False

            st.success("All opinions deleted successfully!")
            st.rerun()

        if st.button("Cancel"):
            st.session_state["confirm_delete_all"] = False
            st.rerun()


# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.caption(
    "CivicSignal AI | Public participation and intelligent analysis"
)
