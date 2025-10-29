"""
Sentiment Analysis Module
Detects patient sentiment (Anxious, Neutral, Reassured) using transformer models.
"""

from typing import Dict, List
import re
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import torch


class MedicalSentimentAnalyzer:
    def __init__(self, use_medical_model: bool = False):
        """
        Initialize sentiment analyzer.
        
        Args:
            use_medical_model: If True, attempts to use medical-specific model
        """
        self.device = 0 if torch.cuda.is_available() else -1
        
        try:
            # Try to use a general sentiment model
            print("Loading sentiment analysis model...")
            self.sentiment_pipeline = pipeline(
                "sentiment-analysis",
                model="distilbert-base-uncased-finetuned-sst-2-english",
                device=self.device
            )
            print("✓ Sentiment model loaded successfully")
        except Exception as e:
            print(f"⚠ Error loading model: {e}")
            self.sentiment_pipeline = None
        
        # Anxiety indicators
        self.anxiety_keywords = {
            'worried', 'concern', 'concerned', 'anxiety', 'anxious', 'nervous',
            'scared', 'afraid', 'fear', 'frightened', 'stressed', 'tense',
            'uneasy', 'troubled', 'distressed', 'overwhelmed'
        }
        
        # Reassurance indicators
        self.reassurance_keywords = {
            'better', 'improving', 'relief', 'good', 'great', 'positive',
            'confident', 'comfortable', 'encouraged', 'hopeful', 'optimistic',
            'glad', 'pleased', 'satisfied', 'grateful', 'thankful'
        }
        
        # Pain/discomfort indicators
        self.pain_keywords = {
            'pain', 'hurt', 'ache', 'discomfort', 'suffering', 'agony',
            'soreness', 'tender', 'painful', 'hurts'
        }
    
    def analyze_sentence_sentiment(self, text: str) -> str:
        """
        Analyze sentiment of a single sentence or phrase.
        
        Args:
            text: Text to analyze
            
        Returns:
            Sentiment label: 'Anxious', 'Neutral', or 'Reassured'
        """
        text_lower = text.lower()
        
        # Rule-based classification for medical context
        anxiety_score = sum(1 for keyword in self.anxiety_keywords if keyword in text_lower)
        reassurance_score = sum(1 for keyword in self.reassurance_keywords if keyword in text_lower)
        pain_score = sum(1 for keyword in self.pain_keywords if keyword in text_lower)
        
        # Check for negative constructions
        has_negation = any(neg in text_lower for neg in ['no', 'not', 'never', "don't", "doesn't", "didn't"])
        
        # Contextual rules
        if anxiety_score > 0 or (pain_score > 0 and 'still' in text_lower):
            return "Anxious"
        
        if reassurance_score > 0 or (has_negation and anxiety_score == 0):
            return "Reassured"
        
        # Use transformer model if available
        if self.sentiment_pipeline and len(text.strip()) > 5:
            try:
                result = self.sentiment_pipeline(text[:512])[0]  # Limit to 512 chars
                label = result['label']
                score = result['score']
                
                if label == 'NEGATIVE' and score > 0.7:
                    return "Anxious"
                elif label == 'POSITIVE' and score > 0.7:
                    return "Reassured"
            except:
                pass
        
        return "Neutral"
    
    def analyze_patient_statements(self, text: str) -> Dict[str, any]:
        """
        Analyze all patient statements in the conversation.
        
        Args:
            text: Full conversation transcript
            
        Returns:
            Dictionary with overall sentiment and per-statement analysis
        """
        lines = text.strip().split('\n')
        patient_statements = []
        
        # Extract patient statements
        for line in lines:
            line = line.strip()
            if line.startswith('Patient:'):
                statement = re.sub(r'^Patient:\s*', '', line)
                if statement:
                    patient_statements.append(statement)
        
        # Analyze each statement
        statement_sentiments = []
        sentiment_counts = {'Anxious': 0, 'Neutral': 0, 'Reassured': 0}
        
        for statement in patient_statements:
            sentiment = self.analyze_sentence_sentiment(statement)
            statement_sentiments.append({
                'statement': statement,
                'sentiment': sentiment
            })
            sentiment_counts[sentiment] += 1
        
        # Determine overall sentiment
        if sentiment_counts['Anxious'] > sentiment_counts['Reassured']:
            overall_sentiment = "Anxious"
        elif sentiment_counts['Reassured'] > sentiment_counts['Anxious']:
            overall_sentiment = "Reassured"
        else:
            overall_sentiment = "Neutral"
        
        # Confidence based on distribution
        total = sum(sentiment_counts.values())
        confidence = max(sentiment_counts.values()) / total if total > 0 else 0
        
        return {
            'overall_sentiment': overall_sentiment,
            'confidence': round(confidence, 2),
            'sentiment_distribution': sentiment_counts,
            'statement_analysis': statement_sentiments
        }
    
    def get_dominant_emotion(self, text: str) -> str:
        """Get the dominant emotion from patient's text."""
        analysis = self.analyze_patient_statements(text)
        return analysis['overall_sentiment']


def analyze_sentiment(text: str, detailed: bool = False) -> Dict:
    """
    Main function to analyze sentiment in medical conversation.
    
    Args:
        text: Medical conversation transcript
        detailed: If True, returns detailed per-statement analysis
        
    Returns:
        Sentiment analysis results
    """
    analyzer = MedicalSentimentAnalyzer()
    
    if detailed:
        return analyzer.analyze_patient_statements(text)
    else:
        result = analyzer.analyze_patient_statements(text)
        return {
            'Sentiment': result['overall_sentiment'],
            'Confidence': result['confidence']
        }


if __name__ == "__main__":
    # Test
    sample_text = """
    Patient: I'm a bit worried about my back pain, but I hope it gets better soon.
    """
    
    result = analyze_sentiment(sample_text)
    import json
    print(json.dumps(result, indent=2))


