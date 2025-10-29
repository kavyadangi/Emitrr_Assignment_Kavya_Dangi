#!/usr/bin/env python3
"""
Setup script for Medical NLP Pipeline
Downloads required models and sets up the environment.
"""

import subprocess
import sys
import os


def run_command(command, description):
    """Run a shell command and print status."""
    print(f"\n{'='*60}")
    print(f"🔧 {description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print(f"✓ {description} - SUCCESS")
        return True
    except subprocess.CalledProcessError as e:
        print(f"⚠ {description} - WARNING")
        print(f"   Error: {e.stderr}")
        return False


def main():
    print("🩺 Medical NLP Pipeline - Setup")
    print("="*60)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    
    print(f"✓ Python version: {sys.version.split()[0]}")
    
    # Install requirements
    print("\n📦 Installing Python packages...")
    run_command(
        f"{sys.executable} -m pip install --upgrade pip",
        "Upgrading pip"
    )
    
    run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing requirements"
    )
    
    # Download spaCy models
    print("\n📥 Downloading spaCy models...")
    
    run_command(
        f"{sys.executable} -m spacy download en_core_web_sm",
        "Downloading en_core_web_sm"
    )
    
    # Try to download medical models
    print("\n🏥 Downloading medical NLP models...")
    
    # SciSpacy models
    run_command(
        f"{sys.executable} -m pip install https://s3-us-west-2.amazonaws.com/ai2-s2-scispacy/releases/v0.5.4/en_core_sci_md-0.5.4.tar.gz",
        "Installing en_core_sci_md (Scientific model)"
    )
    
    run_command(
        f"{sys.executable} -m pip install https://s3-us-west-2.amazonaws.com/ai2-s2-scispacy/releases/v0.5.4/en_ner_bc5cdr_md-0.5.4.tar.gz",
        "Installing en_ner_bc5cdr_md (Biomedical NER)"
    )
    
    # Create directories
    print("\n📁 Creating directories...")
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("models", exist_ok=True)
    os.makedirs("notebooks", exist_ok=True)
    print("✓ Directories created")
    
    print("\n" + "="*60)
    print("✅ Setup complete!")
    print("="*60)
    print("\n🚀 Quick start:")
    print("   python main.py")
    print("\n📓 Or try the Jupyter notebook:")
    print("   jupyter notebook notebooks/medical_nlp_demo.ipynb")
    print()


if __name__ == "__main__":
    main()



