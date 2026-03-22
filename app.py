import streamlit as st
from analyzer import ComplaintAnalyzer
from database import ComplaintDatabase
from datetime import datetime
import os

st.set_page_config(
    page_title="AI Complaint Analysis System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stAlert {
        margin-top: 1rem;
    }
    div[data-testid="stMetricValue"] {
        font-size: 28px;
    }
    .complaint-card {
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        border-left: 4px solid;
    }
    .high-risk {
        border-left-color: #ef4444;
        background-color: #fee;
    }
    .medium-risk {
        border-left-color: #f59e0b;
        background-color: #fef3e2;
    }
    .low-risk {
        border-left-color: #10b981;
        background-color: #e6f7f0;
    }
    </style>
    """, unsafe_allow_html=True)


def init_session_state():
    if 'analyzer' not in st.session_state:
        st.session_state.analyzer = ComplaintAnalyzer()
    if 'database' not in st.session_state:
        try:
            st.session_state.database = ComplaintDatabase()
        except ValueError as e:
            st.error(f"Database initialization error: {e}")
            st.stop()


def get_sentiment_emoji(sentiment):
    return {"positive": "😊", "negative": "😞", "neutral": "😐"}.get(sentiment, "")


def get_risk_emoji(risk):
    return {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(risk, "")


def submit_complaint_form():
    st.header("📝 Submit a Complaint")

    with st.form("complaint_form"):
        st.subheader("Customer Information")
        col1, col2 = st.columns(2)

        with col1:
            customer_name = st.text_input("Name*", placeholder="John Doe")
        with col2:
            customer_email = st.text_input("Email*", placeholder="john@example.com")

        st.subheader("Complaint Details")
        complaint_text = st.text_area(
            "Describe your complaint*",
            placeholder="Please provide details about your complaint...",
            height=150
        )

        submitted = st.form_submit_button("🔍 Analyze & Submit", use_container_width=True)

        if submitted:
            if not customer_name or not customer_email or not complaint_text:
                st.error("Please fill in all required fields.")
                return

            with st.spinner("Analyzing complaint..."):
                analysis = st.session_state.analyzer.analyze_complaint(complaint_text)

                result = st.session_state.database.insert_complaint(
                    complaint_text=complaint_text,
                    customer_name=customer_name,
                    customer_email=customer_email,
                    sentiment=analysis['sentiment'],
                    risk_level=analysis['risk_level'],
                    confidence_score=analysis['confidence_score'],
                    keywords=analysis['keywords']
                )

                if result:
                    st.success("Complaint submitted and analyzed successfully!")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "Sentiment",
                            f"{get_sentiment_emoji(analysis['sentiment'])} {analysis['sentiment'].title()}",
                        )

                    with col2:
                        st.metric(
                            "Risk Level",
                            f"{get_risk_emoji(analysis['risk_level'])} {analysis['risk_level'].title()}",
                        )

                    with col3:
                        st.metric(
                            "Confidence",
                            f"{int(analysis['confidence_score'] * 100)}%"
                        )

                    if analysis['keywords']:
                        st.info(f"**Keywords detected:** {', '.join(analysis['keywords'])}")

                    st.balloons()
                else:
                    st.error("Failed to submit complaint. Please try again.")


def display_statistics():
    st.header("📊 Complaint Statistics")

    stats = st.session_state.database.get_statistics()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Complaints", stats['total'])

    with col2:
        st.metric(
            "High Risk",
            f"🔴 {stats['by_risk']['high']}",
            delta=f"{stats['by_risk']['high']/max(stats['total'], 1)*100:.1f}%"
        )

    with col3:
        st.metric(
            "Negative",
            f"😞 {stats['by_sentiment']['negative']}",
            delta=f"{stats['by_sentiment']['negative']/max(stats['total'], 1)*100:.1f}%"
        )

    with col4:
        st.metric(
            "Positive",
            f"😊 {stats['by_sentiment']['positive']}",
            delta=f"{stats['by_sentiment']['positive']/max(stats['total'], 1)*100:.1f}%"
        )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sentiment Distribution")
        sentiment_data = stats['by_sentiment']
        for sentiment, count in sentiment_data.items():
            emoji = get_sentiment_emoji(sentiment)
            percentage = (count / max(stats['total'], 1)) * 100
            st.write(f"{emoji} **{sentiment.title()}**: {count} ({percentage:.1f}%)")

    with col2:
        st.subheader("Risk Distribution")
        risk_data = stats['by_risk']
        for risk, count in risk_data.items():
            emoji = get_risk_emoji(risk)
            percentage = (count / max(stats['total'], 1)) * 100
            st.write(f"{emoji} **{risk.title()} Risk**: {count} ({percentage:.1f}%)")


def display_complaints():
    st.header("📋 All Complaints")

    col1, col2 = st.columns([1, 1])

    with col1:
        sentiment_filter = st.selectbox(
            "Filter by Sentiment",
            ["All", "Positive", "Negative", "Neutral"]
        )

    with col2:
        risk_filter = st.selectbox(
            "Filter by Risk Level",
            ["All", "High", "Medium", "Low"]
        )

    complaints = st.session_state.database.get_all_complaints()

    if sentiment_filter != "All":
        complaints = [c for c in complaints if c['sentiment'] == sentiment_filter.lower()]

    if risk_filter != "All":
        complaints = [c for c in complaints if c['risk_level'] == risk_filter.lower()]

    st.write(f"Showing {len(complaints)} complaint(s)")

    if not complaints:
        st.info("No complaints found matching the filters.")
        return

    for complaint in complaints:
        risk_class = f"{complaint['risk_level']}-risk"

        st.markdown(f"""
        <div class="complaint-card {risk_class}">
            <h4>{get_risk_emoji(complaint['risk_level'])} {complaint['customer_name']} - {get_sentiment_emoji(complaint['sentiment'])} {complaint['sentiment'].title()}</h4>
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3, col4 = st.columns([2, 1, 1, 1])

        with col1:
            st.write(f"**Email:** {complaint['customer_email']}")
        with col2:
            st.write(f"**Risk:** {complaint['risk_level'].title()}")
        with col3:
            st.write(f"**Confidence:** {int(complaint['confidence_score'] * 100)}%")
        with col4:
            created = datetime.fromisoformat(complaint['created_at'].replace('Z', '+00:00'))
            st.write(f"**Date:** {created.strftime('%Y-%m-%d')}")

        st.write(f"**Complaint:** {complaint['complaint_text']}")

        if complaint.get('keywords'):
            keywords_display = ', '.join(complaint['keywords'][:10])
            st.caption(f"Keywords: {keywords_display}")

        st.divider()


def show_examples():
    st.header("💡 Example Complaints")
    st.write("Click on any example to see how the AI analyzes it:")

    examples = [
        {
            "name": "Sarah Johnson",
            "email": "sarah.j@email.com",
            "text": "Your product is absolutely amazing! The customer service was outstanding and the delivery was quick. I'm extremely satisfied and will definitely recommend to my friends. Thank you for the excellent experience!",
            "expected": "Positive Sentiment, Low Risk"
        },
        {
            "name": "Mike Thompson",
            "email": "mike.t@email.com",
            "text": "I'm very disappointed with the service. The product arrived broken and customer support hasn't responded to my emails. This is unacceptable and I'm quite frustrated with this experience.",
            "expected": "Negative Sentiment, Medium Risk"
        },
        {
            "name": "Jennifer Lee",
            "email": "jennifer.lee@email.com",
            "text": "This is the worst experience I've ever had! I'm contacting my lawyer about this. The product caused injury to my family and I will be reporting this to consumer safety authorities. Expect a lawsuit!",
            "expected": "Negative Sentiment, High Risk"
        },
        {
            "name": "David Chen",
            "email": "david.c@email.com",
            "text": "The product arrived on time and seems to work as described. It's okay for the price. Nothing particularly special but does the job adequately.",
            "expected": "Neutral Sentiment, Low Risk"
        },
        {
            "name": "Lisa Martinez",
            "email": "lisa.m@email.com",
            "text": "I need to speak with a manager immediately. This delayed shipment has caused significant problems for our business. We're considering canceling our contract and will be posting a detailed review on social media.",
            "expected": "Negative Sentiment, Medium-High Risk"
        }
    ]

    for i, example in enumerate(examples):
        with st.expander(f"Example {i+1}: {example['name']} - {example['expected']}"):
            st.write(f"**From:** {example['name']} ({example['email']})")
            st.write(f"**Complaint:** {example['text']}")

            if st.button(f"Analyze Example {i+1}", key=f"example_{i}"):
                analysis = st.session_state.analyzer.analyze_complaint(example['text'])

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Sentiment",
                        f"{get_sentiment_emoji(analysis['sentiment'])} {analysis['sentiment'].title()}",
                    )

                with col2:
                    st.metric(
                        "Risk Level",
                        f"{get_risk_emoji(analysis['risk_level'])} {analysis['risk_level'].title()}",
                    )

                with col3:
                    st.metric(
                        "Confidence",
                        f"{int(analysis['confidence_score'] * 100)}%"
                    )

                if analysis['keywords']:
                    st.info(f"**Keywords:** {', '.join(analysis['keywords'])}")


def main():
    init_session_state()

    st.title("🤖 AI-Powered Complaint Analysis System")
    st.markdown("### Automatically categorize and prioritize customer complaints")

    menu = st.sidebar.radio(
        "Navigation",
        ["Submit Complaint", "View Dashboard", "Statistics", "Examples"],
        index=0
    )

    st.sidebar.divider()
    st.sidebar.info("""
    **How it works:**

    1. Submit a complaint via the form
    2. AI analyzes sentiment (positive/negative/neutral)
    3. AI determines risk level (high/medium/low)
    4. View all complaints in the dashboard
    5. Track statistics and trends
    """)

    if menu == "Submit Complaint":
        submit_complaint_form()
    elif menu == "View Dashboard":
        display_complaints()
    elif menu == "Statistics":
        display_statistics()
    elif menu == "Examples":
        show_examples()


if __name__ == "__main__":
    main()
