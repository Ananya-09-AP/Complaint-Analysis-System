# Deployment Guide for Streamlit Cloud

This guide will help you deploy the AI-Powered Complaint Analysis System to Streamlit Cloud.

## Prerequisites

- GitHub account
- Streamlit Cloud account (free at [share.streamlit.io](https://share.streamlit.io))
- Supabase database credentials

## Step 1: Prepare Your Repository

1. Create a new GitHub repository

2. Copy these files to your repository:
   - `app.py`
   - `analyzer.py`
   - `database.py`
   - `requirements.txt`
   - `.streamlit/config.toml`
   - `README_STREAMLIT.md`

3. Create a `.gitignore` file with:
   ```
   __pycache__/
   *.py[cod]
   .streamlit/secrets.toml
   .env
   venv/
   ```

4. Commit and push to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: AI Complaint Analysis System"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

## Step 2: Deploy to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)

2. Click "New app"

3. Select:
   - **Repository**: Your GitHub repository
   - **Branch**: main
   - **Main file path**: app.py

4. Click "Advanced settings"

5. Set Python version to 3.9 or higher

6. In the "Secrets" section, add:
   ```toml
   VITE_SUPABASE_URL = "your_supabase_url_here"
   VITE_SUPABASE_ANON_KEY = "your_supabase_anon_key_here"
   ```

7. Click "Deploy!"

## Step 3: Verify Deployment

1. Wait for the app to build (usually 2-5 minutes)

2. Once deployed, test the app:
   - Submit a test complaint
   - Check if it appears in the dashboard
   - Verify statistics are updating
   - Test the example complaints

## Troubleshooting

### App Won't Start

- Check that all files are in the repository
- Verify `requirements.txt` is present and correct
- Check the logs in Streamlit Cloud dashboard

### Database Connection Errors

- Verify Supabase credentials in secrets
- Check that the database migration ran successfully
- Ensure RLS policies allow anonymous access

### Import Errors

- Make sure all dependencies are in `requirements.txt`
- Check Python version compatibility
- Review build logs for specific errors

## Environment Variables

The app requires these secrets in Streamlit Cloud:

| Variable | Description | Example |
|----------|-------------|---------|
| VITE_SUPABASE_URL | Your Supabase project URL | https://xxx.supabase.co |
| VITE_SUPABASE_ANON_KEY | Your Supabase anonymous key | eyJhbGci... |

## Local Development vs Cloud

**Local Development:**
- Uses `.env` file for credentials
- Uses `.streamlit/secrets.toml` (if present)
- Run with: `streamlit run app.py`

**Streamlit Cloud:**
- Uses secrets configured in dashboard
- Automatically manages environment
- Auto-deploys on git push

## Updating Your App

1. Make changes locally
2. Test with `streamlit run app.py`
3. Commit and push to GitHub
4. Streamlit Cloud auto-deploys the update

## Custom Domain (Optional)

1. Go to Streamlit Cloud dashboard
2. Click on your app
3. Go to Settings > General
4. Add your custom domain
5. Follow DNS configuration instructions

## Monitoring

- View app logs in Streamlit Cloud dashboard
- Monitor resource usage and performance
- Check analytics for user engagement

## Security Best Practices

1. Never commit `.env` or `.streamlit/secrets.toml`
2. Use environment variables for all credentials
3. Regularly rotate Supabase keys
4. Monitor database access patterns
5. Enable RLS policies on all tables

## Support

For issues:
- Check Streamlit documentation: [docs.streamlit.io](https://docs.streamlit.io)
- Visit Streamlit community: [discuss.streamlit.io](https://discuss.streamlit.io)
- Review Supabase docs: [supabase.com/docs](https://supabase.com/docs)

## Cost

- Streamlit Cloud: Free tier available
- Supabase: Free tier with generous limits
- Total cost for demo: $0

Enjoy your deployed AI Complaint Analysis System!
