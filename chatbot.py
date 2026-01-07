"""
Core chatbot logic for TalentScout Hiring Assistant.
Handles conversation flow, context management, and Gemini LLM interactions.
"""

import re
from typing import Dict, List, Tuple, Optional
import google.genai as genai

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    TEMPERATURE,
    CONVERSATION_END_KEYWORDS,
    REQUIRED_FIELDS,
    SYSTEM_PROMPT,
    API_KEY_VALID
)


class TalentScoutChatbot:
    """Main chatbot class for TalentScout hiring assistant."""

    def __init__(self):
        """Initialize the chatbot with API client and state."""
        self.api_key_valid = API_KEY_VALID
        self.client = None
        
        # Try to initialize Gemini client
        if self.api_key_valid:
            try:
                import google.genai as genai
                self.client = genai.Client(api_key=GEMINI_API_KEY)
            except Exception as e:
                print(f"Warning: Could not initialize Gemini client: {e}")
                self.api_key_valid = False

        # Initialize candidate information dictionary
        self.candidate_info: Dict[str, Optional[str]] = {
            field: None for field in REQUIRED_FIELDS
        }

        # Conversation state flags
        self.technical_questions_generated = False
        self.conversation_ended = False

    # ------------------ BASIC UTILITIES ------------------

    def check_conversation_end(self, user_input: str) -> bool:
        """Check if user wants to end the conversation."""
        return any(keyword in user_input.lower() for keyword in CONVERSATION_END_KEYWORDS)

    def validate_email(self, email: str) -> bool:
        """Validate email format."""
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email))

    def reset_conversation(self):
        """Reset the conversation state."""
        self.candidate_info = {field: None for field in REQUIRED_FIELDS}
        self.technical_questions_generated = False
        self.conversation_ended = False

    # ------------------ INFORMATION EXTRACTION ------------------

    def extract_information(self, user_input: str) -> Dict[str, str]:
        """Extract candidate information from user input using pattern matching."""
        extracted = {}
        text = user_input.strip()
        lower_text = text.lower()

        # Full Name - look for 2-4 words that are alphabetic
        if self.candidate_info["full_name"] is None:
            words = text.split()
            if 2 <= len(words) <= 4 and all(w.replace(".", "").isalpha() for w in words):
                extracted["full_name"] = text.title()

        # Email - pattern matching
        if self.candidate_info["email"] is None:
            email_match = re.search(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", text)
            if email_match and self.validate_email(email_match.group()):
                extracted["email"] = email_match.group().lower()

        # Phone number - 10 digits
        if self.candidate_info["phone_number"] is None:
            phone_match = re.search(r"\b(\d{10}|\d{3}[-.\s]?\d{3}[-.\s]?\d{4})\b", text)
            if phone_match:
                phone = re.sub(r"[-.\s]", "", phone_match.group())
                if len(phone) == 10:
                    extracted["phone_number"] = phone

        # Years of experience
        if self.candidate_info["years_of_experience"] is None:
            exp_match = re.search(r"\b(\d+)\s*(years?|yrs?|yr)\b", lower_text)
            if exp_match:
                extracted["years_of_experience"] = exp_match.group(1)

        # Desired position
        if self.candidate_info["desired_position"] is None:
            positions = [
                "intern", "developer", "engineer", "analyst", "architect",
                "data scientist", "ml engineer", "ai engineer", "devops",
                "backend", "frontend", "full stack", "fullstack",
                "software engineer", "senior", "junior", "lead"
            ]
            for position in positions:
                if position in lower_text:
                    # Extract a reasonable substring around the position
                    start_idx = lower_text.find(position)
                    extract_start = max(0, start_idx - 20)
                    extract_end = min(len(text), start_idx + len(position) + 20)
                    extracted["desired_position"] = text[extract_start:extract_end].strip().title()
                    break

        # Current location
        if self.candidate_info["current_location"] is None:
            locations = ["india", "delhi", "mumbai", "bangalore", "pune", "hyderabad",
                        "chennai", "kolkata", "usa", "uk", "canada", "california",
                        "new york", "san francisco", "london", "toronto"]
            for location in locations:
                if location in lower_text:
                    extracted["current_location"] = location.title()
                    break

        # Tech stack
        if self.candidate_info["tech_stack"] is None:
            technologies = [
                "python", "java", "javascript", "typescript", "c\\+\\+", "c#", "ruby", "go", "rust",
                "django", "flask", "fastapi", "spring", "react", "angular", "vue",
                "node", "nodejs", "express",
                "sql", "mysql", "postgresql", "mongodb", "redis",
                "docker", "kubernetes", "aws", "azure", "gcp",
                "ml", "machine learning", "ai", "artificial intelligence",
                "tensorflow", "pytorch", "scikit-learn"
            ]
            found_techs = []
            for tech in technologies:
                if re.search(r"\b" + tech + r"\b", lower_text, re.IGNORECASE):
                    # Preserve original casing from common names
                    tech_display = tech.replace("\\+\\+", "++").replace("\\", "")
                    found_techs.append(tech_display.title())
            
            if found_techs:
                extracted["tech_stack"] = ", ".join(set(found_techs))

        return extracted

    def update_candidate_info(self, extracted: Dict[str, str]):
        """Update candidate information with extracted data."""
        for field, value in extracted.items():
            if value and self.candidate_info[field] is None:
                self.candidate_info[field] = value

    def missing_fields(self) -> List[str]:
        """Get list of fields that are still missing."""
        return [field for field, value in self.candidate_info.items() if value is None]

    def get_candidate_summary(self) -> Dict:
        """Get summary of collected candidate information."""
        return {
            "candidate_info": self.candidate_info.copy(),
            "conversation_completed": self.conversation_ended
        }

    # ------------------ TECH QUESTIONS GENERATION ------------------

    def generate_technical_questions(self) -> str:
        """Generate technical questions based on tech stack."""
        tech_stack = self.candidate_info["tech_stack"]
        experience = self.candidate_info["years_of_experience"]

        # If API is not available, use fallback questions
        if not self.api_key_valid or self.client is None:
            return self._generate_fallback_questions(tech_stack, experience)

        prompt = f"""You are a technical interviewer for a recruitment agency.

Generate 3-5 relevant technical interview questions based on the following:
- Tech Stack: {tech_stack}
- Experience Level: {experience} years

Requirements:
1. Questions should test different aspects: core concepts, practical application, and best practices
2. Difficulty should match the experience level
3. Questions should be specific to the mentioned technologies
4. Include a mix of theoretical and practical questions
5. Format the output clearly with numbered questions

Generate the questions now:"""

        try:
            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt,
                config={
                    "temperature": 0.8,
                    "max_output_tokens": 800
                }
            )
            
            if response and response.text:
                return response.text.strip()
            else:
                return self._generate_fallback_questions(tech_stack, experience)
                
        except Exception as e:
            print(f"Error generating questions: {e}")
            return self._generate_fallback_questions(tech_stack, experience)

    def _generate_fallback_questions(self, tech_stack: str, experience: str) -> str:
        """Generate basic fallback questions when API is unavailable."""
        techs = [t.strip() for t in tech_stack.split(",")[:3]]  # Take first 3 technologies
        
        questions = [
            f"Thank you for sharing your information! Based on your {experience} years of experience with {tech_stack}, here are some technical questions:\n"
        ]
        
        for i, tech in enumerate(techs, 1):
            questions.append(f"{i}. Can you explain a challenging project where you used {tech}? What were the key technical decisions you made?")
            questions.append(f"{i + len(techs)}. What are some best practices you follow when working with {tech}?")
        
        questions.append(f"\n{len(techs) * 2 + 1}. How do you approach debugging and troubleshooting in your development workflow?")
        
        return "\n\n".join(questions)

    # ------------------ MAIN RESPONSE LOGIC ------------------

    def get_response(self, user_input: str) -> Tuple[str, bool]:
        """
        Process user input and generate appropriate response.
        Returns: (response_text, conversation_ended)
        """
        # Check if user wants to end conversation
        if self.check_conversation_end(user_input):
            self.conversation_ended = True
            return self.farewell(), True

        # Extract information from user input
        extracted = self.extract_information(user_input)
        self.update_candidate_info(extracted)

        # Check what information is still missing
        missing = self.missing_fields()

        # If we still need to collect information
        if missing:
            return self.ask_next_field(missing[0]), False

        # All information collected, generate technical questions if not done yet
        if not self.technical_questions_generated:
            self.technical_questions_generated = True
            questions = self.generate_technical_questions()
            return questions, False

        # After technical questions, wrap up
        return (
            "Thank you for answering the questions! ✅\n\n"
            "Our hiring team will review your profile and technical responses. "
            "We'll contact you within 3-5 business days if your profile matches our requirements.\n\n"
            "Is there anything else you'd like to add or any questions you have for us?"
        ), False

    # ------------------ PROMPTS ------------------

    def ask_next_field(self, field: str) -> str:
        """Generate prompt to ask for the next missing field."""
        prompts = {
            "full_name": "Great! Let's get started. Could you please tell me your full name?",
            "email": "Thank you! What is your email address? I'll use this for further communication.",
            "phone_number": "Perfect! Could you share your 10-digit phone number?",
            "years_of_experience": "Excellent! How many years of professional experience do you have?",
            "desired_position": "Got it! Which role or position are you applying for? (e.g., Software Engineer, Data Analyst, etc.)",
            "current_location": "Thank you! Where are you currently located?",
            "tech_stack": "Almost done! Could you tell me about the technologies you're proficient in? Please mention programming languages, frameworks, databases, and tools you're comfortable with."
        }
        return prompts.get(field, f"Could you provide your {field.replace('_', ' ')}?")

    def farewell(self) -> str:
        """Generate farewell message."""
        return (
            "Thank you for taking the time to speak with me today! 🙏\n\n"
            "Your information has been recorded, and our TalentScout team will review "
            "your profile carefully. If your qualifications match our current openings, "
            "we'll reach out to you within the next few days.\n\n"
            "Best of luck with your job search! Have a great day! 👋"
        )