# Gemini AI Engine Service
import google.generativeai as genai
from app.core.config import settings
from typing import Dict, List, Optional
import json

# Configure Gemini
genai.configure(api_key=settings.GEMINI_API_KEY)


class AIEngine:
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-pro')
    
    def analyze_profile(self, profile_data: Dict) -> str:
        """Analyze student profile and provide insights"""
        prompt = f"""
        You are an expert study-abroad counsellor. Analyze this student's profile and provide insights:
        
        Academic Background:
        - Degree: {profile_data.get('degree')}
        - GPA: {profile_data.get('gpa')}
        - Field of Study: {profile_data.get('field_of_study')}
        - Work Experience: {profile_data.get('work_experience_years', 0)} years
        
        Goals:
        - Preferred Countries: {', '.join(profile_data.get('preferred_countries', []))}
        - Programs: {', '.join(profile_data.get('programs', []))}
        - Career Goals: {profile_data.get('career_goals', 'Not specified')}
        
        Budget:
        - Tuition Budget: ${profile_data.get('tuition_budget')}
        - Living Budget: ${profile_data.get('living_budget')}/month
        
        Exam Scores: {profile_data.get('exam_scores', {})}
        
        Provide a concise analysis covering:
        1. Profile strengths
        2. Areas for improvement
        3. Realistic expectations for university admissions
        4. Recommended next steps
        
        Keep your response clear, encouraging, and actionable.
        """
        
        response = self.model.generate_content(prompt)
        return response.text
    
    def recommend_universities(self, profile_data: Dict, universities: List[Dict]) -> str:
        """Recommend universities based on profile"""
        uni_list = "\n".join([
            f"- {u['name']} ({u['country']}): {u['program']}, Tuition: ${u['tuition_cost']}, Acceptance Rate: {u.get('acceptance_rate', 'N/A')}%"
            for u in universities[:10]  # Limit to 10 for context
        ])
        
        prompt = f"""
        You are an expert study-abroad counsellor. Based on this student's profile, recommend universities from the list below.
        
        Student Profile:
        - GPA: {profile_data.get('gpa')}
        - Field: {profile_data.get('field_of_study')}
        - Budget: ${profile_data.get('tuition_budget')} tuition
        - Preferred Countries: {', '.join(profile_data.get('preferred_countries', []))}
        - Exam Scores: {profile_data.get('exam_scores', {})}
        
        Available Universities:
        {uni_list}
        
        Categorize recommendations as:
        1. **Dream Schools** (Reach - lower acceptance chance)
        2. **Target Schools** (Match - good fit)
        3. **Safe Schools** (Safety - high acceptance chance)
        
        For each category, recommend 2-3 universities and explain why they fit.
        Be realistic about acceptance chances based on the student's profile.
        """
        
        response = self.model.generate_content(prompt)
        return response.text
    
    def chat(self, message: str, context: Dict) -> str:
        """General chat with AI counsellor"""
        profile_summary = f"""
        Student Profile:
        - Degree: {context.get('degree')}
        - GPA: {context.get('gpa')}
        - Field: {context.get('field_of_study')}
        - Countries: {', '.join(context.get('preferred_countries', []))}
        - Budget: ${context.get('tuition_budget')}
        - Current Stage: {context.get('current_stage')}
        """
        
        prompt = f"""
        You are an AI study-abroad counsellor helping a student. Here's their profile:
        
        {profile_summary}
        
        Student's question: {message}
        
        Provide helpful, specific advice. If they ask about universities, suggest they explore the discovery section.
        If they need to take action (like shortlisting or locking universities), guide them clearly.
        Be encouraging and supportive.
        """
        
        response = self.model.generate_content(prompt)
        return response.text
    
    def generate_todos(self, university_data: Dict) -> List[Dict]:
        """Generate application to-dos for a locked university"""
        prompt = f"""
        Generate a list of application tasks for this university:
        
        University: {university_data.get('name')}
        Program: {university_data.get('program')}
        Deadline: {university_data.get('application_deadline', 'Check university website')}
        Requirements: {university_data.get('requirements', {})}
        
        Create 5-8 specific, actionable tasks a student needs to complete for their application.
        Return ONLY a JSON array of objects with this structure:
        [
            {{"title": "Task name", "description": "Details", "category": "document|exam|form|deadline"}},
            ...
        ]
        
        Categories:
        - document: SOP, LORs, transcripts, etc.
        - exam: IELTS, TOEFL, GRE, etc.
        - form: Application forms, essays
        - deadline: Important dates
        """
        
        response = self.model.generate_content(prompt)
        try:
            # Extract JSON from response
            text = response.text.strip()
            # Remove markdown code blocks if present
            if text.startswith("```"):
                text = text.split("```")[1]
                if text.startswith("json"):
                    text = text[4:]
            text = text.strip()
            
            todos = json.loads(text)
            return todos
        except:
            # Fallback to default todos if parsing fails
            return [
                {"title": "Prepare Statement of Purpose", "description": "Write a compelling SOP", "category": "document"},
                {"title": "Request Letters of Recommendation", "description": "Get 2-3 LORs from professors", "category": "document"},
                {"title": "Prepare Academic Transcripts", "description": "Get official transcripts", "category": "document"},
                {"title": "Complete Application Form", "description": "Fill out university application", "category": "form"},
                {"title": "Submit Application", "description": f"Before {university_data.get('application_deadline', 'deadline')}", "category": "deadline"},
            ]


# Singleton instance
ai_engine = AIEngine()
