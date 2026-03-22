import os
from supabase import create_client, Client
from typing import List, Dict, Optional
from datetime import datetime


class ComplaintDatabase:
    def __init__(self):
        try:
            import streamlit as st
            supabase_url = st.secrets.get('VITE_SUPABASE_URL')
            supabase_key = st.secrets.get('VITE_SUPABASE_ANON_KEY')
        except:
            supabase_url = os.getenv('VITE_SUPABASE_URL')
            supabase_key = os.getenv('VITE_SUPABASE_ANON_KEY')

        if not supabase_url or not supabase_key:
            raise ValueError("Supabase credentials not found in environment variables or Streamlit secrets")

        self.client: Client = create_client(supabase_url, supabase_key)

    def insert_complaint(
        self,
        complaint_text: str,
        customer_name: str,
        customer_email: str,
        sentiment: str,
        risk_level: str,
        confidence_score: float,
        keywords: List[str]
    ) -> Optional[Dict]:
        try:
            data = {
                'complaint_text': complaint_text,
                'customer_name': customer_name,
                'customer_email': customer_email,
                'sentiment': sentiment,
                'risk_level': risk_level,
                'confidence_score': confidence_score,
                'keywords': keywords,
                'created_at': datetime.now().isoformat(),
                'updated_at': datetime.now().isoformat()
            }

            result = self.client.table('complaints').insert(data).execute()
            return result.data[0] if result.data else None
        except Exception as e:
            print(f"Error inserting complaint: {e}")
            return None

    def get_all_complaints(self) -> List[Dict]:
        try:
            result = self.client.table('complaints')\
                .select('*')\
                .order('created_at', desc=True)\
                .execute()
            return result.data if result.data else []
        except Exception as e:
            print(f"Error fetching complaints: {e}")
            return []

    def get_complaints_by_sentiment(self, sentiment: str) -> List[Dict]:
        try:
            result = self.client.table('complaints')\
                .select('*')\
                .eq('sentiment', sentiment)\
                .order('created_at', desc=True)\
                .execute()
            return result.data if result.data else []
        except Exception as e:
            print(f"Error fetching complaints by sentiment: {e}")
            return []

    def get_complaints_by_risk(self, risk_level: str) -> List[Dict]:
        try:
            result = self.client.table('complaints')\
                .select('*')\
                .eq('risk_level', risk_level)\
                .order('created_at', desc=True)\
                .execute()
            return result.data if result.data else []
        except Exception as e:
            print(f"Error fetching complaints by risk: {e}")
            return []

    def get_statistics(self) -> Dict:
        try:
            all_complaints = self.get_all_complaints()

            if not all_complaints:
                return {
                    'total': 0,
                    'by_sentiment': {'positive': 0, 'negative': 0, 'neutral': 0},
                    'by_risk': {'high': 0, 'medium': 0, 'low': 0}
                }

            stats = {
                'total': len(all_complaints),
                'by_sentiment': {
                    'positive': len([c for c in all_complaints if c['sentiment'] == 'positive']),
                    'negative': len([c for c in all_complaints if c['sentiment'] == 'negative']),
                    'neutral': len([c for c in all_complaints if c['sentiment'] == 'neutral'])
                },
                'by_risk': {
                    'high': len([c for c in all_complaints if c['risk_level'] == 'high']),
                    'medium': len([c for c in all_complaints if c['risk_level'] == 'medium']),
                    'low': len([c for c in all_complaints if c['risk_level'] == 'low'])
                }
            }

            return stats
        except Exception as e:
            print(f"Error getting statistics: {e}")
            return {
                'total': 0,
                'by_sentiment': {'positive': 0, 'negative': 0, 'neutral': 0},
                'by_risk': {'high': 0, 'medium': 0, 'low': 0}
            }
