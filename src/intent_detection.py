"""
Intent Detection Module
Identifies patient intent from their statements.
"""

from typing import Dict, List
import re


class IntentDetector:
    def __init__(self):
        """Initialize intent detector with intent patterns."""
        
        # Define intent patterns and keywords
        self.intent_patterns = {
            'Seeking reassurance': {
                'patterns': [
                    r'will (i|it) (be|get) (?:better|okay)',
                    r'do (i|you) (need|think)',
                    r'should i (worry|be concerned)',
                    r'is (it|this) (normal|serious)',
                    r'hope (it|i)',
                    r'worried about',
                    r'concerned about',
                ],
                'keywords': ['worry', 'hope', 'concerned', 'scared', 'afraid', 'okay', 'normal']
            },
            'Reporting symptoms': {
                'patterns': [
                    r'i (have|had|feel|felt|experience)',
                    r'my \w+ (hurt|hurts|ache|pain)',
                    r'i (can|could) feel',
                    r'(pain|discomfort|ache) in',
                    r'experiencing',
                ],
                'keywords': ['pain', 'hurt', 'ache', 'discomfort', 'feel', 'symptom', 'experiencing']
            },
            'Providing medical history': {
                'patterns': [
                    r'i (was|went|had|got)',
                    r'(it|this) (was|happened)',
                    r'they (said|told|gave|checked)',
                    r'i (took|received|used)',
                    r'sessions? of',
                ],
                'keywords': ['accident', 'hospital', 'treatment', 'therapy', 'medication', 
                            'doctor', 'emergency', 'sessions', 'ago', 'weeks', 'months']
            },
            'Describing improvement': {
                'patterns': [
                    r'(getting|doing|feeling) better',
                    r'(improved|improving)',
                    r'not as (bad|severe)',
                    r'relief',
                    r'(gone|reduced)',
                ],
                'keywords': ['better', 'improving', 'improved', 'relief', 'recovered', 'healing']
            },
            'Expressing concern': {
                'patterns': [
                    r'worried about',
                    r'concerned (that|about)',
                    r'anxious about',
                    r'(still|continuous|constant)',
                    r'not (going away|getting better)',
                ],
                'keywords': ['worried', 'concerned', 'anxious', 'nervous', 'scared', 'afraid']
            },
            'Asking questions': {
                'patterns': [
                    r'^(what|when|where|why|how|do|does|did|will|would|should|can|could)',
                    r'\?$',
                ],
                'keywords': ['what', 'when', 'where', 'why', 'how']
            },
            'Expressing gratitude': {
                'patterns': [
                    r'thank you',
                    r'appreciate (it|that)',
                    r'grateful',
                ],
                'keywords': ['thank', 'thanks', 'appreciate', 'grateful']
            },
            'Confirming information': {
                'patterns': [
                    r'^yes(,|\.)?',
                    r'^no(,|\.)?',
                    r'i (do|did|was|am)',
                    r'that\'s (right|correct)',
                ],
                'keywords': ['yes', 'no', 'correct', 'right', 'exactly']
            }
        }
    
    def detect_intent(self, statement: str) -> str:
        """
        Detect the intent of a single patient statement.
        
        Args:
            statement: Patient's statement
            
        Returns:
            Detected intent
        """
        statement_lower = statement.lower().strip()
        
        # Score each intent
        intent_scores = {}
        
        for intent, rules in self.intent_patterns.items():
            score = 0
            
            # Check patterns
            for pattern in rules['patterns']:
                if re.search(pattern, statement_lower):
                    score += 2
            
            # Check keywords
            for keyword in rules['keywords']:
                if keyword in statement_lower:
                    score += 1
            
            intent_scores[intent] = score
        
        # Get the intent with highest score
        if max(intent_scores.values()) > 0:
            return max(intent_scores, key=intent_scores.get)
        
        return "General statement"
    
    def analyze_conversation_intents(self, text: str) -> Dict:
        """
        Analyze intents across the entire conversation.
        
        Args:
            text: Full conversation transcript
            
        Returns:
            Dictionary with intent analysis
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
        statement_intents = []
        intent_counts = {}
        
        for statement in patient_statements:
            intent = self.detect_intent(statement)
            statement_intents.append({
                'statement': statement,
                'intent': intent
            })
            intent_counts[intent] = intent_counts.get(intent, 0) + 1
        
        # Determine primary intent
        primary_intent = max(intent_counts, key=intent_counts.get) if intent_counts else "Unknown"
        
        return {
            'primary_intent': primary_intent,
            'intent_distribution': intent_counts,
            'statement_analysis': statement_intents
        }
    
    def get_primary_intent(self, text: str) -> str:
        """Get the primary intent from patient's conversation."""
        analysis = self.analyze_conversation_intents(text)
        return analysis['primary_intent']


def detect_intent(statement: str) -> str:
    """
    Detect intent of a single statement.
    
    Args:
        statement: Patient's statement
        
    Returns:
        Detected intent
    """
    detector = IntentDetector()
    return detector.detect_intent(statement)


def analyze_conversation_intent(text: str, detailed: bool = False) -> Dict:
    """
    Analyze intent in medical conversation.
    
    Args:
        text: Medical conversation transcript
        detailed: If True, returns detailed per-statement analysis
        
    Returns:
        Intent analysis results
    """
    detector = IntentDetector()
    
    if detailed:
        return detector.analyze_conversation_intents(text)
    else:
        result = detector.analyze_conversation_intents(text)
        return {
            'Intent': result['primary_intent']
        }


def analyze_sentiment_and_intent(text: str, statement: str = None) -> Dict:
    """
    Combined sentiment and intent analysis.
    
    Args:
        text: Full conversation transcript
        statement: Specific statement to analyze (optional)
        
    Returns:
        Combined analysis
    """
    try:
        from sentiment_analysis import analyze_sentiment, MedicalSentimentAnalyzer
    except:
        from .sentiment_analysis import analyze_sentiment, MedicalSentimentAnalyzer
    
    if statement:
        # Analyze specific statement
        detector = IntentDetector()
        analyzer = MedicalSentimentAnalyzer()
        
        return {
            'Sentiment': analyzer.analyze_sentence_sentiment(statement),
            'Intent': detector.detect_intent(statement)
        }
    else:
        # Analyze full conversation
        sentiment = analyze_sentiment(text, detailed=False)
        intent = analyze_conversation_intent(text, detailed=False)
        
        return {
            'Sentiment': sentiment['Sentiment'],
            'Intent': intent['Intent']
        }


if __name__ == "__main__":
    # Test
    sample_text = """
    Patient: I'm a bit worried about my back pain, but I hope it gets better soon.
    """
    
    result = detect_intent(sample_text)
    print("Intent:", result)

