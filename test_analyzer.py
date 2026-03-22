from analyzer import ComplaintAnalyzer


def test_analyzer():
    analyzer = ComplaintAnalyzer()

    test_cases = [
        {
            "name": "Positive Complaint",
            "text": "Your product is absolutely amazing! The customer service was outstanding and the delivery was quick. I'm extremely satisfied and will definitely recommend to my friends.",
            "expected_sentiment": "positive",
            "expected_risk": "low"
        },
        {
            "name": "Negative Complaint",
            "text": "I'm very disappointed with the service. The product arrived broken and customer support hasn't responded to my emails. This is unacceptable and I'm quite frustrated.",
            "expected_sentiment": "negative",
            "expected_risk": "medium"
        },
        {
            "name": "High Risk Complaint",
            "text": "This is the worst experience ever! I'm contacting my lawyer about this. The product caused injury to my family and I will be reporting this to consumer safety authorities. Expect a lawsuit!",
            "expected_sentiment": "negative",
            "expected_risk": "high"
        },
        {
            "name": "Neutral Complaint",
            "text": "The product arrived on time and seems to work as described. It's okay for the price. Nothing particularly special but does the job adequately.",
            "expected_sentiment": "neutral",
            "expected_risk": "low"
        },
        {
            "name": "Medium Risk Complaint",
            "text": "I need to speak with a manager immediately. This delayed shipment has caused significant problems. We're considering canceling our contract and posting a review on social media.",
            "expected_sentiment": "negative",
            "expected_risk": "medium"
        }
    ]

    print("=" * 80)
    print("AI Complaint Analyzer Test Results")
    print("=" * 80)
    print()

    for i, test in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test['name']}")
        print(f"Text: {test['text'][:80]}...")
        print()

        result = analyzer.analyze_complaint(test['text'])

        print(f"Expected: Sentiment={test['expected_sentiment']}, Risk={test['expected_risk']}")
        print(f"Got:      Sentiment={result['sentiment']}, Risk={result['risk_level']}")
        print(f"Confidence: {result['confidence_score']:.2f}")
        print(f"Keywords: {', '.join(result['keywords'][:5])}")

        sentiment_match = result['sentiment'] == test['expected_sentiment']
        risk_match = result['risk_level'] == test['expected_risk']

        if sentiment_match and risk_match:
            print("✓ PASS")
        else:
            print("✗ FAIL")

        print("-" * 80)
        print()

    print("Testing completed!")


if __name__ == "__main__":
    test_analyzer()
