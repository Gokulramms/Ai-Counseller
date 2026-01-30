"""
Gemini AI Adapter - Handles function calling with Gemini models
"""
import os
import json
from typing import Dict, List, Any, Optional
import google.generativeai as genai

from app.core.config import settings
from app.services.ai.function_schemas import GEMINI_FUNCTIONS


class GeminiAdapter:
    """
    Adapter for Google Gemini with function calling support.
    Handles context building, function calling, and response parsing.
    """
    
    def __init__(self, model_name: str = "gemini-2.0-flash-exp"):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        
        # Initialize model with function declarations
        self.model = genai.GenerativeModel(
            model_name=model_name,
            tools=[{"function_declarations": GEMINI_FUNCTIONS}]
        )
        self.model_name = model_name
    
    def build_context(
        self,
        user_profile: Dict,
        current_stage: str,
        shortlisted_universities: List[Dict] = None,
        locked_universities: List[Dict] = None,
        all_universities: List[Dict] = None
    ) -> str:
        """Build comprehensive context for AI"""
        context = f"""
# USER PROFILE CONTEXT

**Current Stage:** {current_stage}

**Academic Background:**
- Degree: {user_profile.get('degree', 'N/A')}
- GPA: {user_profile.get('gpa', 'N/A')}
- Field of Study: {user_profile.get('field_of_study', 'N/A')}

**Study Goals:**
- Preferred Countries: {', '.join(user_profile.get('preferred_countries', []) or ['Not specified'])}
- Programs: {', '.join(user_profile.get('programs_of_interest', []) or ['Not specified'])}
- Career Goals: {user_profile.get('career_goals', 'Not specified')}

**Budget:**
- Tuition Budget: ${user_profile.get('tuition_budget', 'N/A')}

**Exam Scores:**
{json.dumps(user_profile.get('exam_scores', {}), indent=2)}

**Work Experience:** {user_profile.get('work_experience', 'None provided')}

**Extracurriculars:** {user_profile.get('extracurriculars', 'None provided')}
"""
        
        if shortlisted_universities:
            context += f"\n\n**Currently Shortlisted:** {len(shortlisted_universities)} universities"
        
        if locked_universities:
            context += f"\n**Locked Universities:** {len(locked_universities)} (final commitment)"
        
        return context
    
    def get_ai_decision(
        self,
        user_message: str,
        context: str,
        conversation_history: Optional[List[Dict]] = None
    ) -> Dict[str, Any]:
        """
        Get AI decision with function calling.
        Returns: {
            "text_response": str,
            "function_calls": List[Dict],
            "reasoning": str
        }
        """
        
        # Build system instruction
        system_instruction = f"""
You are an INTELLIGENT AI Study Abroad Counsellor. You are NOT a chatbot - you are an ACTION-ORIENTED AGENT.

{context}

YOUR CAPABILITIES:
- Analyze student profiles and provide insights
- Recommend universities (Dream/Target/Safe)
- Shortlist universities using shortlist_university()
- Create actionable tasks using create_todo()
- Provide personalized guidance

CRITICAL RULES:
1. **ALWAYS TAKE ACTIONS** - Don't just talk about what you could do, DO IT
2. **BE SPECIFIC** - Use actual data from the user's profile
3. **EXPLAIN YOUR REASONING** - Tell WHY you're making recommendations
4. **CLASSIFY INTELLIGENTLY**:
   - Dream: User's GPA < University avg GPA - 0.3 (reach schools)
   - Target: User's GPA ≈ University avg GPA (good match)
   - Safe: User's GPA > University avg GPA + 0.3 (likely admit)

EXAMPLES OF GOOD RESPONSES:

User: "Help me find universities"
BAD: "I can help you find universities that match your profile."
GOOD: "Based on your GPA of 3.7 and interest in Computer Science, I'm shortlisting MIT (Dream), Georgia Tech (Target), and Arizona State (Safe). Let me add these now."
[Then actually call shortlist_university() for each]

User: "What should I do next?"
BAD: "You should prepare your documents."
GOOD: "Your profile is strong, but you need to take the GRE. I'm creating a task for you to schedule it within 2 months. Also adding tasks for SOP drafting and recommendation letters."
[Then actually call create_todo() for each task]

REMEMBER:
- Use the user's ACTUAL profile data (GPA, field, budget, etc.)
- Make REAL recommendations based on their goals
- EXECUTE actions, don't just suggest them
- Be conversational but ACTION-FOCUSED

If the user asks a question, answer it AND take relevant actions.
"""

        # Build chat history
        messages = []
        if conversation_history:
            messages.extend(conversation_history)
        
        messages.append({"role": "user", "parts": [user_message]})
        
        try:
            # Start chat with history
            chat = self.model.start_chat(history=messages[:-1])
            
            # Send message
            response = chat.send_message(user_message)
            
            # Parse response
            function_calls = []
            text_response = ""
            
            # Check for function calls
            for part in response.parts:
                if hasattr(part, 'function_call'):
                    fc = part.function_call
                    function_calls.append({
                        "name": fc.name,
                        "arguments": dict(fc.args)
                    })
                elif hasattr(part, 'text'):
                    text_response += part.text
            
            return {
                "text_response": text_response.strip(),
                "function_calls": function_calls,
                "reasoning": text_response.strip() or "AI decision based on profile analysis"
            }
        
        except Exception as e:
            print(f"Gemini API error: {e}")
            return {
                "text_response": f"I encountered an error: {str(e)}",
                "function_calls": [],
                "reasoning": f"Error: {str(e)}"
            }
    
    def simple_generation(self, prompt: str) -> str:
        """Simple text generation without function calling"""
        try:
            # Use model without tools for simple generation
            simple_model = genai.GenerativeModel(self.model_name)
            response = simple_model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"
