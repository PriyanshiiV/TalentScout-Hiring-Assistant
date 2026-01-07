"""
Script to help set up the .env file for TalentScout Hiring Assistant
"""
import os

def create_env_file():
    """Create .env file with API key configuration."""
    env_content = """# Google Gemini API Configuration
# Get your API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY=AIzaSyDR6ijgAuoGtfIeJpArpRTl15g4ylwx0MQ
GEMINI_MODEL=gemini-pro
TEMPERATURE=0.7
"""
    
    env_path = ".env"
    
    if os.path.exists(env_path):
        print(f"⚠️  {env_path} file already exists!")
        response = input("Do you want to overwrite it? (y/n): ")
        if response.lower() != 'y':
            print("Cancelled.")
            return
    
    try:
        with open(env_path, 'w') as f:
            f.write(env_content)
        print(f"✅ Successfully created {env_path} file!")
        print("📝 Please verify your API key is correct in the .env file")
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")

if __name__ == "__main__":
    create_env_file()

