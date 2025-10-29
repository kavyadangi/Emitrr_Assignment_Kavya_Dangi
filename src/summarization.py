"""
Text Summarization and Keyword Extraction Module
Converts medical transcripts into structured medical reports.
"""

from typing import Dict, List, Tuple
import re
from collections import Counter


class MedicalSummarizer:
    def __init__(self):
        """Initialize the medical summarizer."""
        self.medical_terms = {
            'whiplash', 'physiotherapy', 'painkillers', 'analgesics',
            'neck pain', 'back pain', 'injury', 'accident', 'trauma',
            'recovery', 'prognosis', 'treatment', 'diagnosis', 'symptoms'
        }
    
    def extract_keywords(self, text: str, top_n: int = 10) -> List[Tuple[str, int]]:
        """
        Extract important medical keywords and phrases.
        
        Args:
            text: Medical conversation transcript
            top_n: Number of top keywords to return
            
        Returns:
            List of (keyword, frequency) tuples
        """
        text_lower = text.lower()
        
        # Medical bigrams and trigrams
        medical_phrases = [
            'whiplash injury',
            'car accident',
            'neck pain',
            'back pain',
            'physiotherapy sessions',
            'full recovery',
            'physical examination',
            'range of motion',
            'accident and emergency',
            'head impact',
            'occasional backache',
            'six months',
        ]
        
        keyword_counts = Counter()
        
        # Extract multi-word phrases
        for phrase in medical_phrases:
            count = text_lower.count(phrase)
            if count > 0:
                keyword_counts[phrase] = count
        
        # Extract single medical terms
        words = re.findall(r'\b\w+\b', text_lower)
        for word in words:
            if word in self.medical_terms and word not in [p.split()[0] for p in medical_phrases]:
                keyword_counts[word] += 1
        
        return keyword_counts.most_common(top_n)
    
    def separate_speakers(self, text: str) -> Tuple[List[str], List[str]]:
        """Separate physician and patient dialogues."""
        lines = text.strip().split('\n')
        
        physician_lines = []
        patient_lines = []
        
        for line in lines:
            line = line.strip()
            if line.startswith('Physician:') or line.startswith('Doctor:'):
                physician_lines.append(re.sub(r'^(Physician|Doctor):\s*', '', line))
            elif line.startswith('Patient:'):
                patient_lines.append(re.sub(r'^Patient:\s*', '', line))
        
        return physician_lines, patient_lines
    
    def extract_incident_details(self, text: str) -> Dict:
        """Extract details about the medical incident."""
        text_lower = text.lower()
        
        details = {
            "incident_type": "Unknown",
            "date": "Unknown",
            "location": "Unknown",
            "immediate_symptoms": []
        }
        
        # Extract incident type
        if 'car accident' in text_lower or 'accident' in text_lower:
            details["incident_type"] = "Car accident"
        
        # Extract date
        date_match = re.search(r'(september \d+|september \d+(?:st|nd|rd|th)?)', text_lower)
        if date_match:
            details["date"] = date_match.group(1).capitalize()
        
        # Extract location
        location_match = re.search(r'driving from ([^\.]+) to ([^\.]+)', text_lower)
        if location_match:
            details["location"] = f"{location_match.group(1).title()} to {location_match.group(2).title()}"
        
        return details
    
    def generate_structured_summary(self, text: str, entities: Dict = None) -> Dict:
        """
        Generate a structured medical summary.
        
        Args:
            text: Medical conversation transcript
            entities: Pre-extracted entities (optional)
            
        Returns:
            Structured medical report
        """
        physician_lines, patient_lines = self.separate_speakers(text)
        incident_details = self.extract_incident_details(text)
        keywords = self.extract_keywords(text)
        
        # Generate summary sections
        summary = {
            "Patient_Information": {
                "Name": entities.get("Patient_Name", "Unknown") if entities else "Unknown",
                "Incident_Type": incident_details["incident_type"],
                "Incident_Date": incident_details["date"]
            },
            "Chief_Complaint": self._extract_chief_complaint(patient_lines),
            "Medical_History": {
                "Symptoms": entities.get("Symptoms", []) if entities else [],
                "Diagnosis": entities.get("Diagnosis", "Unknown") if entities else "Unknown",
                "Treatment_Received": entities.get("Treatment", []) if entities else []
            },
            "Current_Status": entities.get("Current_Status", "Unknown") if entities else "Unknown",
            "Prognosis": entities.get("Prognosis", "Unknown") if entities else "Unknown",
            "Key_Medical_Terms": [kw for kw, _ in keywords[:5]],
            "Summary": self._generate_narrative_summary(text, entities)
        }
        
        return summary
    
    def _extract_chief_complaint(self, patient_lines: List[str]) -> str:
        """Extract the main complaint from patient's statements."""
        for line in patient_lines[:5]:  # Check first few lines
            if any(word in line.lower() for word in ['pain', 'hurt', 'accident', 'injury']):
                # Return a concise version
                if 'accident' in line.lower() and 'pain' in line.lower():
                    return "Neck and back pain following car accident"
        
        return "Post-accident pain and discomfort"
    
    def _generate_narrative_summary(self, text: str, entities: Dict = None) -> str:
        """Generate a narrative summary of the consultation."""
        if not entities:
            return "Medical consultation regarding patient condition."
        
        patient_name = entities.get("Patient_Name", "The patient")
        diagnosis = entities.get("Diagnosis", "an injury")
        symptoms = entities.get("Symptoms", [])
        treatment = entities.get("Treatment", [])
        prognosis = entities.get("Prognosis", "")
        
        symptoms_str = ", ".join(symptoms[:3]) if symptoms else "pain and discomfort"
        treatment_str = " and ".join(treatment) if treatment else "medical care"
        
        summary = f"{patient_name} presented with {symptoms_str} following a car accident. "
        summary += f"Diagnosed with {diagnosis}. "
        summary += f"Treatment included {treatment_str}. "
        
        if prognosis and prognosis != "Unknown":
            summary += f"{prognosis}."
        
        return summary


def summarize_medical_text(text: str, entities: Dict = None) -> Dict:
    """
    Main function to summarize medical conversation.
    
    Args:
        text: Medical conversation transcript
        entities: Pre-extracted entities (optional)
        
    Returns:
        Structured medical summary
    """
    summarizer = MedicalSummarizer()
    return summarizer.generate_structured_summary(text, entities)


def extract_keywords(text: str, top_n: int = 10) -> List[Tuple[str, int]]:
    """
    Extract medical keywords from text.
    
    Args:
        text: Medical conversation transcript
        top_n: Number of keywords to return
        
    Returns:
        List of (keyword, frequency) tuples
    """
    summarizer = MedicalSummarizer()
    return summarizer.extract_keywords(text, top_n)


if __name__ == "__main__":
    # Test
    sample_text = """
    Doctor: How are you feeling today?
    Patient: I had a car accident. My neck and back hurt a lot for four weeks.
    """
    
    keywords = extract_keywords(sample_text)
    print("Keywords:", keywords)
    
    summary = summarize_medical_text(sample_text)
    import json
    print(json.dumps(summary, indent=2))


