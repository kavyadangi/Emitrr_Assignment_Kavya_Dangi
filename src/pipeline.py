"""
Complete Medical NLP Pipeline
Integrates all components: NER, Summarization, Sentiment, Intent, and SOAP generation.
"""

import json
from typing import Dict
from .ner_extraction import extract_medical_entities
from .summarization import summarize_medical_text, extract_keywords
from .sentiment_analysis import analyze_sentiment
from .intent_detection import analyze_conversation_intent
from .soap_generation import generate_soap_note


class MedicalNLPPipeline:
    def __init__(self):
        """Initialize the complete medical NLP pipeline."""
        print("🩺 Initializing Medical NLP Pipeline...")
        print("=" * 60)
    
    def process_transcript(self, text: str, generate_soap: bool = True) -> Dict:
        """
        Process a complete medical transcript through the NLP pipeline.
        
        Args:
            text: Medical conversation transcript
            generate_soap: Whether to generate SOAP note (default: True)
            
        Returns:
            Complete analysis results
        """
        results = {}
        
        # 1. Named Entity Recognition
        print("\n📍 Step 1: Named Entity Recognition (NER)")
        print("-" * 60)
        entities = extract_medical_entities(text)
        results['entities'] = entities
        print("✓ Extracted medical entities")
        self._print_dict(entities)
        
        # 2. Text Summarization
        print("\n📍 Step 2: Text Summarization")
        print("-" * 60)
        summary = summarize_medical_text(text, entities)
        results['summary'] = summary
        print("✓ Generated structured summary")
        
        # 3. Keyword Extraction
        print("\n📍 Step 3: Keyword Extraction")
        print("-" * 60)
        keywords = extract_keywords(text, top_n=10)
        results['keywords'] = [{"keyword": kw, "frequency": freq} for kw, freq in keywords]
        print("✓ Extracted medical keywords:")
        for kw, freq in keywords[:5]:
            print(f"   • {kw} (frequency: {freq})")
        
        # 4. Sentiment Analysis
        print("\n📍 Step 4: Sentiment Analysis")
        print("-" * 60)
        sentiment = analyze_sentiment(text, detailed=True)
        results['sentiment'] = {
            'overall_sentiment': sentiment['overall_sentiment'],
            'confidence': sentiment['confidence'],
            'distribution': sentiment['sentiment_distribution']
        }
        print(f"✓ Overall Sentiment: {sentiment['overall_sentiment']}")
        print(f"   Confidence: {sentiment['confidence']:.0%}")
        print(f"   Distribution: {sentiment['sentiment_distribution']}")
        
        # 5. Intent Detection
        print("\n📍 Step 5: Intent Detection")
        print("-" * 60)
        intent = analyze_conversation_intent(text, detailed=True)
        results['intent'] = {
            'primary_intent': intent['primary_intent'],
            'distribution': intent['intent_distribution']
        }
        print(f"✓ Primary Intent: {intent['primary_intent']}")
        print(f"   Distribution: {intent['intent_distribution']}")
        
        # 6. SOAP Note Generation (Bonus)
        if generate_soap:
            print("\n📍 Step 6: SOAP Note Generation (BONUS)")
            print("-" * 60)
            soap_note = generate_soap_note(text, entities)
            results['soap_note'] = soap_note
            print("✓ Generated SOAP note")
            self._print_soap_note(soap_note)
        
        return results
    
    def generate_json_report(self, results: Dict) -> str:
        """Generate JSON report from results."""
        return json.dumps(results, indent=2, ensure_ascii=False)
    
    def save_report(self, results: Dict, output_path: str):
        """Save analysis report to file."""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"\n💾 Report saved to: {output_path}")
    
    def _print_dict(self, d: Dict, indent: int = 0):
        """Pretty print dictionary."""
        for key, value in d.items():
            if isinstance(value, dict):
                print("   " * indent + f"{key}:")
                self._print_dict(value, indent + 1)
            elif isinstance(value, list):
                print("   " * indent + f"{key}: {', '.join(map(str, value))}")
            else:
                print("   " * indent + f"{key}: {value}")
    
    def _print_soap_note(self, soap: Dict):
        """Pretty print SOAP note."""
        sections = ['Subjective', 'Objective', 'Assessment', 'Plan']
        for section in sections:
            if section in soap:
                print(f"\n   {section.upper()}:")
                if isinstance(soap[section], dict):
                    for key, value in soap[section].items():
                        print(f"      • {key}: {value}")
                else:
                    print(f"      {soap[section]}")


def process_medical_transcript(transcript_path: str, output_path: str = None, 
                               generate_soap: bool = True) -> Dict:
    """
    Process a medical transcript file through the complete pipeline.
    
    Args:
        transcript_path: Path to the transcript file
        output_path: Path to save the output JSON (optional)
        generate_soap: Whether to generate SOAP note
        
    Returns:
        Complete analysis results
    """
    # Read transcript
    with open(transcript_path, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Process through pipeline
    pipeline = MedicalNLPPipeline()
    results = pipeline.process_transcript(text, generate_soap=generate_soap)
    
    # Save if output path provided
    if output_path:
        pipeline.save_report(results, output_path)
    
    return results


def analyze_statement(statement: str) -> Dict:
    """
    Quick analysis of a single patient statement.
    
    Args:
        statement: Patient's statement
        
    Returns:
        Sentiment and intent analysis
    """
    from .sentiment_analysis import MedicalSentimentAnalyzer
    from .intent_detection import IntentDetector
    
    analyzer = MedicalSentimentAnalyzer()
    detector = IntentDetector()
    
    return {
        "Sentiment": analyzer.analyze_sentence_sentiment(statement),
        "Intent": detector.detect_intent(statement)
    }


if __name__ == "__main__":
    # Example usage
    sample_text = """
    Physician: How are you feeling today?
    Patient: I had a car accident. My neck and back hurt a lot for four weeks.
    Physician: Did you receive treatment?
    Patient: Yes, I had ten physiotherapy sessions, and now I only have occasional back pain.
    """
    
    pipeline = MedicalNLPPipeline()
    results = pipeline.process_transcript(sample_text)
    
    print("\n" + "=" * 60)
    print("📊 COMPLETE ANALYSIS")
    print("=" * 60)
    print(pipeline.generate_json_report(results))


