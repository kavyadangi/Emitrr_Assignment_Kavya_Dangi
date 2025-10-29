#!/usr/bin/env python3
"""
Simple example demonstrating the Medical NLP Pipeline.
This script shows all major features with clear output.
"""

import sys
import json
from pathlib import Path

# Add src to path
sys.path.append('src')

from src.pipeline import MedicalNLPPipeline, analyze_statement


def print_section(title):
    """Print a formatted section header."""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")


def example_1_quick_analysis():
    """Example 1: Quick analysis of a single statement."""
    print_section("EXAMPLE 1: Quick Statement Analysis")
    
    statement = "I'm a bit worried about my back pain, but I hope it gets better soon."
    
    print(f"Statement: {statement}\n")
    
    result = analyze_statement(statement)
    
    print("Analysis:")
    print(f"  Sentiment: {result['Sentiment']}")
    print(f"  Intent: {result['Intent']}")


def example_2_short_conversation():
    """Example 2: Process a short conversation."""
    print_section("EXAMPLE 2: Short Conversation Processing")
    
    conversation = """
    Physician: How are you feeling today?
    Patient: I had a car accident. My neck and back hurt a lot for four weeks.
    Physician: Did you receive treatment?
    Patient: Yes, I had ten physiotherapy sessions, and now I only have occasional back pain.
    """
    
    print("Conversation:")
    print(conversation)
    print("\nProcessing...\n")
    
    pipeline = MedicalNLPPipeline()
    results = pipeline.process_transcript(conversation, generate_soap=True)
    
    # Display key results
    print("\n📋 EXTRACTED ENTITIES:")
    for key, value in results['entities'].items():
        if isinstance(value, list):
            print(f"  {key}: {', '.join(value) if value else 'None'}")
        else:
            print(f"  {key}: {value}")
    
    print("\n😊 SENTIMENT:")
    print(f"  Overall: {results['sentiment']['overall_sentiment']}")
    print(f"  Confidence: {results['sentiment']['confidence']:.0%}")
    
    print("\n🎯 INTENT:")
    print(f"  Primary: {results['intent']['primary_intent']}")
    
    print("\n📝 SOAP NOTE PREVIEW:")
    soap = results['soap_note']
    print(f"  Chief Complaint: {soap['Subjective']['Chief_Complaint']}")
    print(f"  Diagnosis: {soap['Assessment']['Diagnosis']}")
    print(f"  Severity: {soap['Assessment']['Severity']}")


def example_3_full_conversation():
    """Example 3: Process the full sample conversation."""
    print_section("EXAMPLE 3: Full Sample Conversation")
    
    # Load full conversation
    conversation_file = Path('data/sample_conversation.txt')
    
    if not conversation_file.exists():
        print("⚠ Sample conversation file not found!")
        print("  Expected location: data/sample_conversation.txt")
        return
    
    with open(conversation_file, 'r', encoding='utf-8') as f:
        conversation = f.read()
    
    print(f"📄 Loaded conversation from: {conversation_file}")
    print(f"   Length: {len(conversation)} characters")
    print(f"   Lines: {len(conversation.split(chr(10)))}")
    print("\nProcessing full conversation...\n")
    
    pipeline = MedicalNLPPipeline()
    results = pipeline.process_transcript(conversation, generate_soap=True)
    
    # Save results
    output_file = Path('outputs/example_results.json')
    output_file.parent.mkdir(exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Full results saved to: {output_file}")
    print("\n📊 Summary:")
    print(f"  Patient: {results['entities']['Patient_Name']}")
    print(f"  Diagnosis: {results['entities']['Diagnosis']}")
    print(f"  Symptoms: {len(results['entities']['Symptoms'])} identified")
    print(f"  Treatment: {len(results['entities']['Treatment'])} items")
    print(f"  Sentiment: {results['sentiment']['overall_sentiment']}")
    print(f"  Primary Intent: {results['intent']['primary_intent']}")


def example_4_custom_processing():
    """Example 4: Custom processing with individual components."""
    print_section("EXAMPLE 4: Using Individual Components")
    
    from src.ner_extraction import MedicalNER
    from src.sentiment_analysis import MedicalSentimentAnalyzer
    from src.intent_detection import IntentDetector
    
    # Test text
    text = "Patient: I'm still experiencing some discomfort, but it's getting better."
    
    print(f"Text: {text}\n")
    
    # NER
    ner = MedicalNER()
    symptoms = ner.extract_symptoms(text)
    print(f"✓ Symptoms detected: {symptoms if symptoms else 'None'}")
    
    # Sentiment
    analyzer = MedicalSentimentAnalyzer()
    sentiment = analyzer.analyze_sentence_sentiment(text)
    print(f"✓ Sentiment: {sentiment}")
    
    # Intent
    detector = IntentDetector()
    intent = detector.detect_intent(text)
    print(f"✓ Intent: {intent}")


def main():
    """Run all examples."""
    print("\n" + "🩺" * 40)
    print(" " * 15 + "MEDICAL NLP PIPELINE")
    print(" " * 20 + "Usage Examples")
    print("🩺" * 40)
    
    try:
        # Run examples
        example_1_quick_analysis()
        example_2_short_conversation()
        example_3_full_conversation()
        example_4_custom_processing()
        
        # Summary
        print_section("✅ Examples Complete!")
        print("Next steps:")
        print("  • Try 'python main.py' for command-line interface")
        print("  • Open 'notebooks/medical_nlp_demo.ipynb' for interactive demo")
        print("  • Read 'README.md' for full documentation")
        print("  • Check 'QUICK_REFERENCE.md' for common tasks")
        print()
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nTroubleshooting:")
        print("  1. Run 'python setup.py' to install dependencies")
        print("  2. Run 'python test_pipeline.py' to verify installation")
        print("  3. Check 'SETUP_INSTRUCTIONS.md' for help")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()



