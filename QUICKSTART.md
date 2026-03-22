# Quick Start Guide

Get your AI Complaint Analysis System running in 3 minutes!

## Option 1: Local Development (Fastest)

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## Option 2: Using the Run Script

```bash
chmod +x run.sh
./run.sh
```

## What You Can Do

1. **Submit Complaints**: Go to "Submit Complaint" and fill out the form
2. **View Analytics**: Check the "Statistics" page for insights
3. **Browse All Complaints**: See all submitted complaints with filters
4. **Test Examples**: Try the 5 pre-configured example complaints

## Example Complaints to Try

**Positive Feedback:**
> Your product is absolutely amazing! The customer service was outstanding and the delivery was quick. I'm extremely satisfied!

Expected: Positive sentiment, Low risk

**High Risk Issue:**
> This is terrible! I'm contacting my lawyer about this. The product caused injury and I will be reporting this to authorities. Lawsuit incoming!

Expected: Negative sentiment, High risk

## Key Features

- Real-time AI analysis
- Automatic sentiment detection
- Risk level prioritization
- Keyword extraction
- Confidence scoring
- Full database persistence
- Interactive dashboard
- Statistical analytics

## Database

The system automatically stores all complaints in Supabase with:
- Customer information
- Complaint text
- AI analysis results
- Timestamps
- Keywords

## Need Help?

- Check `README_STREAMLIT.md` for full documentation
- See `DEPLOYMENT_GUIDE.md` for deployment instructions
- Run `python test_analyzer.py` to verify the AI works

## Architecture

```
User Input → AI Analyzer → Database → Dashboard
                ↓
        Sentiment Analysis
        Risk Prioritization
        Keyword Extraction
```

That's it! You're ready to analyze complaints with AI.
