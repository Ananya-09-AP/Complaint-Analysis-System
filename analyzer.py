import re
from typing import Dict, List, Tuple


class ComplaintAnalyzer:
    def __init__(self):
        self.negative_keywords = [
            'terrible', 'horrible', 'worst', 'awful', 'disgusting', 'disappointed',
            'angry', 'furious', 'frustrated', 'unacceptable', 'pathetic', 'useless',
            'broken', 'failed', 'failure', 'never', 'hate', 'regret', 'waste',
            'poor', 'bad', 'unsatisfied', 'unhappy', 'rude', 'slow', 'delayed'
        ]

        self.positive_keywords = [
            'excellent', 'great', 'amazing', 'wonderful', 'fantastic', 'perfect',
            'love', 'happy', 'satisfied', 'impressed', 'outstanding', 'brilliant',
            'thank', 'appreciate', 'helpful', 'friendly', 'quick', 'efficient',
            'professional', 'recommend', 'best', 'good', 'nice', 'pleasant'
        ]

        self.high_risk_keywords = [
            'lawsuit', 'lawyer', 'attorney', 'legal', 'sue', 'court', 'discrimination',
            'harassment', 'safety', 'injury', 'hurt', 'damage', 'health', 'emergency',
            'danger', 'threat', 'police', 'media', 'social media', 'review', 'report',
            'regulator', 'cancel', 'refund', 'never again', 'boycott'
        ]

        self.medium_risk_keywords = [
            'complaint', 'complain', 'disappointed', 'unhappy', 'unsatisfied',
            'frustrated', 'annoyed', 'inconvenient', 'problem', 'issue', 'concern',
            'manager', 'supervisor', 'escalate', 'unacceptable'
        ]

    def extract_keywords(self, text: str) -> List[str]:
        words = re.findall(r'\b\w+\b', text.lower())

        found_keywords = []
        all_keywords = set(self.negative_keywords + self.positive_keywords +
                          self.high_risk_keywords + self.medium_risk_keywords)

        for word in words:
            if word in all_keywords:
                found_keywords.append(word)

        return list(set(found_keywords))

    def analyze_sentiment(self, text: str) -> Tuple[str, float]:
        text_lower = text.lower()
        words = re.findall(r'\b\w+\b', text_lower)

        positive_count = sum(1 for word in words if word in self.positive_keywords)
        negative_count = sum(1 for word in words if word in self.negative_keywords)

        total_sentiment_words = positive_count + negative_count

        if total_sentiment_words == 0:
            return 'neutral', 0.5

        sentiment_score = positive_count / total_sentiment_words

        if sentiment_score > 0.6:
            sentiment = 'positive'
            confidence = min(sentiment_score, 0.95)
        elif sentiment_score < 0.4:
            sentiment = 'negative'
            confidence = min(1 - sentiment_score, 0.95)
        else:
            sentiment = 'neutral'
            confidence = 0.6

        return sentiment, round(confidence, 2)

    def analyze_risk(self, text: str, sentiment: str) -> Tuple[str, float]:
        text_lower = text.lower()
        words = re.findall(r'\b\w+\b', text_lower)

        high_risk_count = sum(1 for word in words if word in self.high_risk_keywords)
        medium_risk_count = sum(1 for word in words if word in self.medium_risk_keywords)

        if high_risk_count >= 2 or (high_risk_count >= 1 and sentiment == 'negative'):
            risk_level = 'high'
            confidence = min(0.85 + (high_risk_count * 0.05), 0.98)
        elif high_risk_count == 1 or medium_risk_count >= 2:
            risk_level = 'medium'
            confidence = 0.75
        elif sentiment == 'negative':
            risk_level = 'medium'
            confidence = 0.65
        elif sentiment == 'neutral':
            risk_level = 'low'
            confidence = 0.70
        else:
            risk_level = 'low'
            confidence = 0.80

        return risk_level, round(confidence, 2)

    def analyze_complaint(self, text: str) -> Dict:
        sentiment, sentiment_confidence = self.analyze_sentiment(text)
        risk_level, risk_confidence = self.analyze_risk(text, sentiment)
        keywords = self.extract_keywords(text)

        overall_confidence = (sentiment_confidence + risk_confidence) / 2

        return {
            'sentiment': sentiment,
            'risk_level': risk_level,
            'confidence_score': round(overall_confidence, 2),
            'keywords': keywords,
            'analysis': {
                'sentiment_confidence': sentiment_confidence,
                'risk_confidence': risk_confidence
            }
        }
