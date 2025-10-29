# 📖 Setup Instructions - Medical NLP Pipeline

Complete step-by-step guide to set up and run the Medical NLP Pipeline.

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.8+** installed ([Download Python](https://www.python.org/downloads/))
- **pip** (Python package manager, comes with Python)
- **4GB+ RAM** (8GB recommended)
- **Internet connection** (for downloading models)
- (Optional) **CUDA-capable GPU** for faster processing

## 🚀 Installation Steps

### Step 1: Verify Python Installation

Open a terminal/command prompt and check your Python version:

```bash
python --version
```

You should see `Python 3.8` or higher.

### Step 2: Navigate to Project Directory

```bash
cd Emitrr
```

### Step 3: Create Virtual Environment (Recommended)

Creating a virtual environment keeps dependencies isolated.

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 4: Run Automated Setup

We provide an automated setup script:

```bash
python setup.py
```

This will:
- ✅ Upgrade pip
- ✅ Install all Python dependencies
- ✅ Download spaCy models
- ✅ Download medical NLP models (SciSpacy)
- ✅ Create necessary directories

**Note**: This may take 5-10 minutes depending on your internet speed.

### Step 5: Verify Installation

Run the test suite:

```bash
python test_pipeline.py
```

If all tests pass, you're ready to go! 🎉

## 🎯 Quick Start

### Option 1: Command Line

Process the sample conversation:

```bash
python main.py
```

### Option 2: Jupyter Notebook

Launch the interactive notebook:

```bash
jupyter notebook notebooks/medical_nlp_demo.ipynb
```

### Option 3: Python Script

```python
from src.pipeline import MedicalNLPPipeline

# Load conversation
with open('data/sample_conversation.txt', 'r') as f:
    text = f.read()

# Process
pipeline = MedicalNLPPipeline()
results = pipeline.process_transcript(text)

# View results
import json
print(json.dumps(results, indent=2))
```

## 🔧 Manual Installation (If Automated Setup Fails)

### 1. Install Core Dependencies

```bash
pip install --upgrade pip
pip install spacy transformers torch pandas numpy scikit-learn
```

### 2. Install spaCy Models

```bash
python -m spacy download en_core_web_sm
```

### 3. Install SciSpacy

```bash
pip install scispacy
```

### 4. Download Medical Models

```bash
pip install https://s3-us-west-2.amazonaws.com/ai2-s2-scispacy/releases/v0.5.4/en_core_sci_md-0.5.4.tar.gz
```

### 5. Install Additional Libraries

```bash
pip install keybert sentence-transformers nltk jupyter
```

### 6. Download NLTK Data

```python
python -c "import nltk; nltk.download('punkt')"
```

## ⚠️ Troubleshooting

### Issue: ModuleNotFoundError

**Solution**: Make sure you activated the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Issue: spaCy model not found

**Solution**: Download the model manually:
```bash
python -m spacy download en_core_web_sm
```

### Issue: SSL Certificate Error (Windows)

**Solution**: 
```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### Issue: Torch installation fails

**Solution**: Install PyTorch separately:
```bash
# CPU version
pip install torch torchvision torchaudio

# GPU version (CUDA 11.8)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Issue: Out of memory

**Solution**: Close other applications or upgrade RAM. The system needs at least 4GB free RAM.

### Issue: Transformers download slow

**Solution**: The first run downloads transformer models (~500MB). Be patient or:
```python
from transformers import pipeline
pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
```

## 📦 What Gets Installed?

### Python Packages (~1GB)
- spaCy (NLP framework)
- Transformers (HuggingFace)
- PyTorch (Deep learning)
- SciSpacy (Medical NLP)
- KeyBERT (Keyword extraction)
- Jupyter (Interactive notebooks)

### Models (~500MB)
- en_core_web_sm (English NLP)
- en_core_sci_md (Scientific text)
- en_ner_bc5cdr_md (Biomedical NER)
- DistilBERT (Sentiment analysis)

**Total disk space needed**: ~1.5-2GB

## 🧪 Testing Your Installation

### Quick Test

```bash
python -c "from src.pipeline import MedicalNLPPipeline; print('✅ Installation successful!')"
```

### Full Test Suite

```bash
python test_pipeline.py
```

Expected output:
```
✅ All tests passed! The pipeline is ready to use.
```

## 📚 Usage Examples

### Example 1: Process Custom File

```bash
python main.py --input my_conversation.txt --output results.json
```

### Example 2: Analyze Single Statement

```bash
python main.py --statement "I'm worried about my pain"
```

### Example 3: Skip SOAP Note

```bash
python main.py --no-soap
```

## 🔄 Updating

To update to the latest version:

```bash
git pull
pip install -r requirements.txt --upgrade
```

## 🗑️ Uninstalling

To remove the virtual environment:

```bash
# Deactivate
deactivate

# Remove directory
# Windows
rmdir /s venv

# Linux/Mac
rm -rf venv
```

## 💡 Tips

1. **Use virtual environment** to avoid conflicts
2. **Run setup.py first** for automated installation
3. **Check test_pipeline.py** to verify everything works
4. **Start with sample data** before processing your own
5. **Use Jupyter notebook** for interactive exploration

## 🆘 Getting Help

If you encounter issues:

1. Check this troubleshooting section
2. Run `python test_pipeline.py` to identify the problem
3. Check that you're using Python 3.8+
4. Ensure you have internet connection for model downloads
5. Try manual installation steps

## ✅ Verification Checklist

Before proceeding, verify:

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] All packages installed (`pip list`)
- [ ] spaCy models downloaded
- [ ] Test suite passes
- [ ] Sample conversation exists in `data/`
- [ ] Can run `python main.py` without errors

## 🎓 Next Steps

Once installed:

1. ✅ Run `python main.py` to process sample conversation
2. ✅ Open Jupyter notebook for interactive demo
3. ✅ Read README.md for detailed documentation
4. ✅ Explore the source code in `src/`
5. ✅ Try processing your own medical transcripts

---

**Need help?** Check the README.md or open an issue!



