#!/usr/bin/env python3
"""
Main script to run the Medical NLP Pipeline from command line.

Usage:
    python main.py                          # Process sample conversation
    python main.py --input path/to/file.txt # Process custom file
    python main.py --help                   # Show help
"""

import argparse
import sys
from pathlib import Path

# Add src to path
sys.path.append('src')

from src.pipeline import MedicalNLPPipeline, process_medical_transcript, analyze_statement


def main():
    parser = argparse.ArgumentParser(
        description='Medical NLP Pipeline - Process medical transcripts',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                                    # Process sample conversation
  python main.py -i data/conversation.txt           # Process custom file
  python main.py -i input.txt -o results.json       # Save results
  python main.py -s "I'm worried about my pain"     # Analyze single statement
        """
    )
    
    parser.add_argument(
        '-i', '--input',
        type=str,
        default='data/sample_conversation.txt',
        help='Input transcript file (default: data/sample_conversation.txt)'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        help='Output JSON file path (optional)'
    )
    
    parser.add_argument(
        '--no-soap',
        action='store_true',
        help='Skip SOAP note generation'
    )
    
    parser.add_argument(
        '-s', '--statement',
        type=str,
        help='Analyze a single patient statement'
    )
    
    args = parser.parse_args()
    
    # Analyze single statement
    if args.statement:
        print("🩺 Analyzing Single Statement")
        print("=" * 80)
        print(f"Statement: {args.statement}\n")
        
        result = analyze_statement(args.statement)
        
        import json
        print(json.dumps(result, indent=2))
        return
    
    # Process full transcript
    input_path = Path(args.input)
    
    if not input_path.exists():
        print(f"❌ Error: Input file not found: {input_path}")
        sys.exit(1)
    
    print(f"🩺 Medical NLP Pipeline")
    print("=" * 80)
    print(f"Input: {input_path}")
    if args.output:
        print(f"Output: {args.output}")
    print()
    
    # Process the transcript
    results = process_medical_transcript(
        str(input_path),
        args.output,
        generate_soap=not args.no_soap
    )
    
    print("\n" + "=" * 80)
    print("✅ Processing Complete!")
    print("=" * 80)
    
    if args.output:
        print(f"📄 Results saved to: {args.output}")
    else:
        print("💡 Tip: Use -o to save results to a JSON file")


if __name__ == "__main__":
    main()


