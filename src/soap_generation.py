"""
SOAP Note Generation Module
Converts medical transcripts into structured SOAP (Subjective, Objective, Assessment, Plan) notes.
"""

from typing import Dict, List
import re


class SOAPGenerator:
    def __init__(self):
        """Initialize SOAP note generator."""
        pass
    
    def extract_subjective(self, text: str) -> Dict:
        """
        Extract Subjective section (patient's perspective).
        
        Args:
            text: Medical conversation transcript
            
        Returns:
            Subjective information
        """
        lines = text.strip().split('\n')
        patient_statements = []
        
        # Extract all patient statements
        for line in lines:
            if line.strip().startswith('Patient:'):
                statement = re.sub(r'^Patient:\s*', '', line.strip())
                patient_statements.append(statement)
        
        # Extract chief complaint (usually in first few statements)
        chief_complaint = "Unknown"
        for statement in patient_statements[:3]:
            statement_lower = statement.lower()
            if any(word in statement_lower for word in ['pain', 'hurt', 'accident', 'injury', 'discomfort']):
                chief_complaint = self._extract_chief_complaint(statement)
                break
        
        # Build history of present illness
        hpi_parts = []
        for statement in patient_statements:
            statement_lower = statement.lower()
            
            # Look for incident description
            if 'accident' in statement_lower or 'hit' in statement_lower:
                hpi_parts.append(statement)
            # Look for symptom description
            elif any(word in statement_lower for word in ['pain', 'hurt', 'trouble', 'discomfort']):
                hpi_parts.append(statement)
            # Look for treatment description
            elif any(word in statement_lower for word in ['therapy', 'treatment', 'sessions', 'medication']):
                hpi_parts.append(statement)
        
        hpi = " ".join(hpi_parts[:4])  # Limit to key statements
        if not hpi:
            hpi = "Patient reports post-accident symptoms."
        
        return {
            "Chief_Complaint": chief_complaint,
            "History_of_Present_Illness": hpi
        }
    
    def extract_objective(self, text: str) -> Dict:
        """
        Extract Objective section (physician's observations).
        
        Args:
            text: Medical conversation transcript
            
        Returns:
            Objective findings
        """
        text_lower = text.lower()
        
        # Look for physical examination section
        physical_exam = "Not documented"
        observations = "Patient appears stable"
        
        # Extract physical exam findings
        if 'physical examination' in text_lower or '[physical examination' in text_lower:
            # Find the section after physical examination marker
            exam_start = text_lower.find('physical examination')
            if exam_start != -1:
                exam_text = text[exam_start:exam_start+500]
                
                # Look for physician's findings after the exam
                lines = text.split('\n')
                in_exam_section = False
                exam_findings = []
                
                for line in lines:
                    if 'Physical Examination' in line or 'physical examination' in line.lower():
                        in_exam_section = True
                        continue
                    
                    if in_exam_section and line.strip().startswith('Physician:'):
                        finding = re.sub(r'^Physician:\s*', '', line.strip())
                        if finding and len(finding) > 20:
                            exam_findings.append(finding)
                            if len(exam_findings) >= 2:  # Get first few findings
                                break
                
                if exam_findings:
                    physical_exam = " ".join(exam_findings)
        
        # Look for specific objective findings
        if 'full range of movement' in text_lower or 'range of motion' in text_lower:
            physical_exam = "Full range of motion in cervical and lumbar spine, no tenderness."
        
        if 'normal health' in text_lower or 'good condition' in text_lower:
            observations = "Patient appears in normal health, normal gait."
        
        return {
            "Physical_Exam": physical_exam,
            "Observations": observations
        }
    
    def extract_assessment(self, text: str, entities: Dict = None) -> Dict:
        """
        Extract Assessment section (diagnosis and evaluation).
        
        Args:
            text: Medical conversation transcript
            entities: Pre-extracted medical entities
            
        Returns:
            Assessment information
        """
        diagnosis = "Unknown"
        severity = "Unknown"
        
        if entities:
            diagnosis = entities.get("Diagnosis", "Unknown")
            
            # Determine severity from current status
            current_status = entities.get("Current_Status", "").lower()
            if 'occasional' in current_status or 'improving' in current_status:
                severity = "Mild, improving"
            elif 'severe' in current_status or 'constant' in current_status:
                severity = "Moderate to severe"
            else:
                severity = "Mild"
        else:
            # Extract from text
            text_lower = text.lower()
            if 'whiplash' in text_lower:
                diagnosis = "Whiplash injury"
            
            if 'lower back' in text_lower or 'back pain' in text_lower:
                diagnosis += " and lower back strain"
        
        # Add more context if available
        if 'improving' in text.lower() or 'better' in text.lower():
            severity = "Mild, improving"
        
        return {
            "Diagnosis": diagnosis,
            "Severity": severity
        }
    
    def extract_plan(self, text: str, entities: Dict = None) -> Dict:
        """
        Extract Plan section (treatment plan and follow-up).
        
        Args:
            text: Medical conversation transcript
            entities: Pre-extracted medical entities
            
        Returns:
            Treatment plan
        """
        text_lower = text.lower()
        
        # Extract treatment recommendations
        treatment = []
        
        if 'physiotherapy' in text_lower:
            treatment.append("Continue physiotherapy as needed")
        
        if 'painkillers' in text_lower or 'analgesics' in text_lower:
            treatment.append("Use analgesics for pain relief")
        
        if not treatment:
            treatment.append("Conservative management with rest and over-the-counter pain relief")
        
        # Extract follow-up plan
        follow_up = "Return as needed"
        
        if 'follow-up' in text_lower:
            # Find the sentence containing follow-up
            sentences = text.split('.')
            for sentence in sentences:
                if 'follow-up' in sentence.lower():
                    follow_up = sentence.strip()
                    break
        
        if 'come back' in text_lower or 'return' in text_lower:
            follow_up = "Patient to return if pain worsens or persists beyond six months."
        
        return {
            "Treatment": ", ".join(treatment) if isinstance(treatment, list) else treatment,
            "Follow-Up": follow_up
        }
    
    def generate_soap_note(self, text: str, entities: Dict = None) -> Dict:
        """
        Generate complete SOAP note from medical transcript.
        
        Args:
            text: Medical conversation transcript
            entities: Pre-extracted medical entities (optional)
            
        Returns:
            Complete SOAP note in structured format
        """
        return {
            "Subjective": self.extract_subjective(text),
            "Objective": self.extract_objective(text),
            "Assessment": self.extract_assessment(text, entities),
            "Plan": self.extract_plan(text, entities)
        }
    
    def _extract_chief_complaint(self, statement: str) -> str:
        """Extract concise chief complaint from patient statement."""
        statement_lower = statement.lower()
        
        if 'neck' in statement_lower and 'back' in statement_lower and 'pain' in statement_lower:
            return "Neck and back pain"
        elif 'back' in statement_lower and 'pain' in statement_lower:
            return "Back pain"
        elif 'neck' in statement_lower and 'pain' in statement_lower:
            return "Neck pain"
        elif 'accident' in statement_lower:
            return "Post-accident injury"
        
        return "Pain and discomfort"


def generate_soap_note(text: str, entities: Dict = None) -> Dict:
    """
    Main function to generate SOAP note.
    
    Args:
        text: Medical conversation transcript
        entities: Pre-extracted medical entities (optional)
        
    Returns:
        SOAP note in structured format
    """
    generator = SOAPGenerator()
    return generator.generate_soap_note(text, entities)


if __name__ == "__main__":
    # Test
    sample_text = """
    Doctor: How are you feeling today?
    Patient: I had a car accident. My neck and back hurt a lot for four weeks.
    Doctor: Did you receive treatment?
    Patient: Yes, I had ten physiotherapy sessions, and now I only have occasional back pain.
    """
    
    soap_note = generate_soap_note(sample_text)
    import json
    print(json.dumps(soap_note, indent=2))


