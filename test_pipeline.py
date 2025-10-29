#!/usr/bin/env python3
"""
Quick test script to verify the Medical NLP Pipeline works correctly.
"""

import sys
import json
from pathlib import Path

# Add src to path
sys.path.append('src')

def test_imports():
    """Test that all modules can be imported."""
    print("=" * 80)
    print("TEST 1: Importing modules")
    print("=" * 80)
    
    try:
        from src.ner_extraction import extract_medical_entities
        print("✓ ner_extraction imported")
        
        from src.summarization import summarize_medical_text, extract_keywords
        print("✓ summarization imported")
        
        from src.sentiment_analysis import analyze_sentiment
        print("✓ sentiment_analysis imported")
        
        from src.intent_detection import analyze_conversation_intent
        print("✓ intent_detection imported")
        
        from src.soap_generation import generate_soap_note
        print("✓ soap_generation imported")
        
        from src.pipeline import MedicalNLPPipeline
        print("✓ pipeline imported")
        
        print("\n✅ All modules imported successfully!\n")
        return True
    except Exception as e:
        print(f"\n❌ Import error: {e}\n")
        return False


def test_basic_functionality():
    """Test basic functionality with a simple example."""
    print("=" * 80)
    print("TEST 2: Basic functionality")
    print("=" * 80)
    
    try:
        from src.pipeline import analyze_statement
        
        # Test statement
        statement = "I'm a bit worried about my back pain, but I hope it gets better soon."
        
        print(f"Test statement: {statement}\n")
        
        result = analyze_statement(statement)
        
        print("Result:")
        print(json.dumps(result, indent=2))
        
        assert 'Sentiment' in result
        assert 'Intent' in result
        
        print("\n✅ Basic functionality test passed!\n")
        return True
    except Exception as e:
        print(f"\n❌ Test failed: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def test_full_pipeline():
    """Test the complete pipeline with sample conversation."""
    print("=" * 80)
    print("TEST 3: Full pipeline")
    print("=" * 80)
    
    try:
        from src.pipeline import MedicalNLPPipeline
        
        # Simple test conversation
        test_text = """
        Physician: How are you feeling today?
        Patient: I had a car accident. My neck and back hurt a lot for four weeks.
        Physician: Did you receive treatment?
        Patient: Yes, I had ten physiotherapy sessions, and now I only have occasional back pain.
        """
        
        print("Processing test conversation...\n")
        
        pipeline = MedicalNLPPipeline()
        results = pipeline.process_transcript(test_text, generate_soap=True)
        
        # Check that all expected keys are present
        expected_keys = ['entities', 'summary', 'keywords', 'sentiment', 'intent', 'soap_note']
        
        for key in expected_keys:
            assert key in results, f"Missing key: {key}"
            print(f"✓ {key} present")
        
        print("\n✅ Full pipeline test passed!\n")
        return True
    except Exception as e:
        print(f"\n❌ Test failed: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def main():
    print("\n🩺 Medical NLP Pipeline - Test Suite")
    print("=" * 80)
    print()
    
    results = []
    
    # Run tests
    results.append(("Module Imports", test_imports()))
    results.append(("Basic Functionality", test_basic_functionality()))
    results.append(("Full Pipeline", test_full_pipeline()))
    
    # Summary
    print("=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    
    total_tests = len(results)
    passed_tests = sum(1 for _, passed in results if passed)
    
    for test_name, passed in results:
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name:30s} {status}")
    
    print()
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")
    print(f"Success Rate: {passed_tests/total_tests*100:.0f}%")
    print("=" * 80)
    
    if passed_tests == total_tests:
        print("\n🎉 All tests passed! The pipeline is ready to use.")
        print("\n🚀 Try running: python main.py")
    else:
        print("\n⚠ Some tests failed. Please check the errors above.")
        sys.exit(1)


if __name__ == "__main__":
    main()



