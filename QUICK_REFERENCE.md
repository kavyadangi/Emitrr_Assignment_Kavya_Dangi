# 🚀 Quick Reference Guide

Fast reference for common tasks in the Medical NLP Pipeline.

## 📥 Installation

```bash
# One-line setup
python setup.py

# Or manual
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

## 🎯 Basic Usage

### Command Line

```bash
# Process sample conversation
python main.py

# Process custom file
python main.py -i conversation.txt

# Save results
python main.py -i input.txt -o output.json

# Analyze single statement
python main.py -s "I'm worried about my pain"

# Skip SOAP note
python main.py --no-soap
```

### Python API

```python
from src.pipeline import MedicalNLPPipeline

# Initialize
pipeline = MedicalNLPPipeline()

# Process text
with open('data/sample_conversation.txt') as f:
    text = f.read()

results = pipeline.process_transcript(text, generate_soap=True)

# Access results
print(results['entities'])      # Medical entities
print(results['sentiment'])     # Sentiment analysis
print(results['intent'])        # Intent detection
print(results['soap_note'])     # SOAP note
```

## 🧩 Individual Components

### 1. Named Entity Recognition

```python
from src.ner_extraction import extract_medical_entities

entities = extract_medical_entities(text)
# Returns: {"Patient_Name": "...", "Symptoms": [...], ...}
```

### 2. Summarization

```python
from src.summarization import summarize_medical_text, extract_keywords

summary = summarize_medical_text(text, entities)
keywords = extract_keywords(text, top_n=10)
```

### 3. Sentiment Analysis

```python
from src.sentiment_analysis import analyze_sentiment

# Simple
sentiment = analyze_sentiment(text, detailed=False)
# Returns: {"Sentiment": "Anxious", "Confidence": 0.85}

# Detailed
sentiment = analyze_sentiment(text, detailed=True)
# Returns: Full per-statement analysis
```

### 4. Intent Detection

```python
from src.intent_detection import detect_intent, analyze_conversation_intent

# Single statement
intent = detect_intent("I'm worried about my pain")

# Full conversation
intent = analyze_conversation_intent(text, detailed=False)
# Returns: {"Intent": "Seeking reassurance"}
```

### 5. SOAP Note Generation

```python
from src.soap_generation import generate_soap_note

soap = generate_soap_note(text, entities)
# Returns: {"Subjective": {...}, "Objective": {...}, ...}
```

## 📊 Expected Output Formats

### Entities (NER)
```json
{
  "Patient_Name": "Janet Jones",
  "Symptoms": ["Neck pain", "Back pain", "Head impact"],
  "Diagnosis": "Whiplash injury",
  "Treatment": ["10 physiotherapy sessions", "Painkillers"],
  "Current_Status": "Occasional backache",
  "Prognosis": "Full recovery expected within six months"
}
```

### Sentiment
```json
{
  "Sentiment": "Anxious",
  "Intent": "Seeking reassurance"
}
```

### SOAP Note
```json
{
  "Subjective": {
    "Chief_Complaint": "Neck and back pain",
    "History_of_Present_Illness": "..."
  },
  "Objective": {
    "Physical_Exam": "...",
    "Observations": "..."
  },
  "Assessment": {
    "Diagnosis": "Whiplash injury",
    "Severity": "Mild, improving"
  },
  "Plan": {
    "Treatment": "...",
    "Follow-Up": "..."
  }
}
```

## 🛠️ Common Tasks

### Task 1: Process Multiple Files

```python
from pathlib import Path
from src.pipeline import process_medical_transcript

input_dir = Path('data/conversations')
output_dir = Path('outputs')

for file in input_dir.glob('*.txt'):
    output_file = output_dir / f"{file.stem}_analysis.json"
    process_medical_transcript(str(file), str(output_file))
    print(f"✓ Processed {file.name}")
```

### Task 2: Batch Analysis

```python
from src.pipeline import MedicalNLPPipeline
import json

pipeline = MedicalNLPPipeline()
conversations = [
    "Doctor: How are you? Patient: I have back pain.",
    "Doctor: Any symptoms? Patient: Headache and nausea.",
]

results = []
for conv in conversations:
    result = pipeline.process_transcript(conv, generate_soap=False)
    results.append(result)

# Save batch results
with open('batch_results.json', 'w') as f:
    json.dump(results, f, indent=2)
```

### Task 3: Extract Only Specific Info

```python
# Extract only symptoms
from src.ner_extraction import MedicalNER

ner = MedicalNER()
symptoms = ner.extract_symptoms(text)
print(symptoms)

# Extract only sentiment
from src.sentiment_analysis import MedicalSentimentAnalyzer

analyzer = MedicalSentimentAnalyzer()
sentiment = analyzer.get_dominant_emotion(text)
print(sentiment)
```

### Task 4: Custom Processing

```python
from src.pipeline import MedicalNLPPipeline

class CustomPipeline(MedicalNLPPipeline):
    def process_with_custom_logic(self, text):
        results = self.process_transcript(text)
        
        # Add custom processing
        if results['sentiment']['overall_sentiment'] == 'Anxious':
            results['recommendation'] = "Consider follow-up counseling"
        
        return results

pipeline = CustomPipeline()
results = pipeline.process_with_custom_logic(text)
```

## 🔧 Configuration

### Disable Warnings

```python
import warnings
warnings.filterwarnings('ignore')

import logging
logging.getLogger('transformers').setLevel(logging.ERROR)
```

### Use GPU (if available)

```python
import torch

if torch.cuda.is_available():
    print(f"✓ GPU available: {torch.cuda.get_device_name(0)}")
else:
    print("ℹ Using CPU")
```

## 📈 Performance Tips

1. **Batch Processing**: Process multiple files in one session
2. **Skip SOAP**: Use `--no-soap` if not needed
3. **GPU**: Use GPU for 3-5x speedup
4. **Cache Models**: Models are cached after first load

## 🐛 Debugging

### Enable Verbose Output

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Test Individual Components

```python
# Test NER only
from src.ner_extraction import extract_medical_entities
entities = extract_medical_entities("Patient has back pain")
print(entities)

# Test Sentiment only
from src.sentiment_analysis import analyze_sentiment
sentiment = analyze_sentiment("I'm worried", detailed=False)
print(sentiment)
```

### Check Model Loading

```python
import spacy

try:
    nlp = spacy.load("en_core_sci_md")
    print("✓ Medical model loaded")
except:
    print("⚠ Medical model not found")
```

## 📚 File Formats

### Input Format

Plain text file with speaker labels:

```
Physician: How are you feeling today?
Patient: I have back pain.
Physician: How long have you had this pain?
Patient: About two weeks.
```

### Output Format

JSON with structured data:

```json
{
  "entities": {...},
  "sentiment": {...},
  "intent": {...},
  "soap_note": {...}
}
```

## 🔑 Key Functions

| Function | Purpose | Import |
|----------|---------|--------|
| `extract_medical_entities()` | Extract NER | `from src.ner_extraction import ...` |
| `summarize_medical_text()` | Summarize text | `from src.summarization import ...` |
| `analyze_sentiment()` | Detect sentiment | `from src.sentiment_analysis import ...` |
| `detect_intent()` | Find intent | `from src.intent_detection import ...` |
| `generate_soap_note()` | Create SOAP | `from src.soap_generation import ...` |
| `MedicalNLPPipeline()` | Complete pipeline | `from src.pipeline import ...` |

## ⚡ Quick Examples

### Example 1: Minimal

```python
from src.pipeline import analyze_statement

result = analyze_statement("I'm worried about my pain")
print(result)
```

### Example 2: Full Pipeline

```python
from src.pipeline import MedicalNLPPipeline

pipeline = MedicalNLPPipeline()
results = pipeline.process_transcript(text, generate_soap=True)
```

### Example 3: Save Results

```python
from src.pipeline import process_medical_transcript

process_medical_transcript(
    'data/sample_conversation.txt',
    'outputs/results.json',
    generate_soap=True
)
```

## 📞 Help

```bash
# Command line help
python main.py --help

# Test installation
python test_pipeline.py

# Interactive notebook
jupyter notebook notebooks/medical_nlp_demo.ipynb
```

## 🎓 Learning Path

1. Start with `python main.py` to see the pipeline in action
2. Open `notebooks/medical_nlp_demo.ipynb` for interactive exploration
3. Read `README.md` for detailed documentation
4. Explore source code in `src/` for implementation details
5. Try processing your own conversations

---

**Quick Links:**
- 📖 [Full README](README.md)
- 🔧 [Setup Instructions](SETUP_INSTRUCTIONS.md)
- 📓 [Jupyter Notebook](notebooks/medical_nlp_demo.ipynb)
- 🧪 [Test Suite](test_pipeline.py)



