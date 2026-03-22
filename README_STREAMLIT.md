# AI-Powered Complaint Analysis System

An intelligent complaint management system that automatically analyzes customer complaints, categorizes sentiment (positive/negative/neutral), and prioritizes by risk level (high/medium/low) using AI.

## Features

- **Automated Sentiment Analysis**: Classifies complaints as positive, negative, or neutral
- **Risk Prioritization**: Categorizes complaints as high, medium, or low risk
- **Keyword Extraction**: Identifies important keywords from complaints
- **Real-time Dashboard**: View all complaints with filtering options
- **Statistics Dashboard**: Track complaint trends and distributions
- **Confidence Scoring**: Shows confidence level of AI analysis
- **Database Integration**: Stores all complaints in Supabase database

## How It Works

The system uses a rule-based AI analyzer that:
1. Analyzes text for sentiment using keyword matching
2. Identifies high-risk keywords (legal terms, threats, safety issues)
3. Calculates confidence scores for predictions
4. Stores results in a Supabase database
5. Provides real-time analytics and filtering

## Local Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
The `.env` file already contains the Supabase credentials.

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser to `http://localhost:8501`

## Deploying to Streamlit Cloud

1. Push your code to GitHub

2. Go to [share.streamlit.io](https://share.streamlit.io)

3. Click "New app"

4. Select your repository and branch

5. Set the main file path to `app.py`

6. Add secrets in the Streamlit Cloud dashboard:
   - Go to App Settings > Secrets
   - Add the following:
   ```toml
   VITE_SUPABASE_URL = "your_supabase_url"
   VITE_SUPABASE_ANON_KEY = "your_supabase_anon_key"
   ```

7. Deploy!

## File Structure

```
.
├── app.py                  # Main Streamlit application
├── analyzer.py             # AI analysis logic
├── database.py             # Supabase database operations
├── requirements.txt        # Python dependencies
├── .streamlit/
│   ├── config.toml        # Streamlit configuration
│   └── secrets.toml       # Local secrets (for development)
└── .env                   # Environment variables
```

## Example Complaints

The system includes 5 pre-configured examples demonstrating different scenarios:

1. **Positive/Low Risk**: Happy customer with excellent service
2. **Negative/Medium Risk**: Disappointed customer with broken product
3. **Negative/High Risk**: Legal threat with injury claim
4. **Neutral/Low Risk**: Average experience feedback
5. **Negative/Medium-High Risk**: Business impact with social media threat

## Database Schema

The system uses a Supabase PostgreSQL database with the following structure:

**complaints table:**
- `id`: UUID primary key
- `complaint_text`: Text content of complaint
- `customer_name`: Customer name
- `customer_email`: Customer email
- `sentiment`: positive/negative/neutral
- `risk_level`: high/medium/low
- `confidence_score`: 0.0 to 1.0
- `keywords`: Array of extracted keywords
- `created_at`: Timestamp
- `updated_at`: Timestamp

## AI Analysis Details

### Sentiment Analysis
- **Positive**: Uses keywords like "excellent", "great", "amazing", "love"
- **Negative**: Uses keywords like "terrible", "awful", "disappointed", "hate"
- **Neutral**: No strong sentiment indicators

### Risk Prioritization
- **High Risk**: Legal terms, safety issues, threats, injuries
- **Medium Risk**: Escalations, complaints, manager requests
- **Low Risk**: General feedback, positive comments

### Confidence Scoring
- Based on keyword density and clarity of sentiment
- Ranges from 0.0 to 1.0
- Higher scores indicate more confident predictions

## Usage Tips

1. **Submit Complaints**: Use the form to submit new complaints
2. **View Dashboard**: See all complaints with filtering options
3. **Check Statistics**: Monitor trends and distributions
4. **Review Examples**: Test the AI with pre-configured examples

## Technologies Used

- **Streamlit**: Web application framework
- **Supabase**: PostgreSQL database with real-time capabilities
- **Python**: Backend logic and AI analysis
- **Rule-based AI**: Keyword matching and pattern recognition

## License

This project is provided as-is for demonstration purposes.
