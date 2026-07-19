import os
from google import genai
from google.genai import types

API_KEY = "MY_API_KEY"

try:
    client = genai.Client(api_key=API_KEY)
except Exception as init_err:
    print(f"[FATAL ERROR] Failed to initialize client framework: {init_err}")


def draft_email(rough_notes: str, tone: str) -> str:
    """
    Uses Gemini to transform messy notes into a structured email draft.
    """
    system_instruction = (
        "You are an elite corporate communications assistant. "
        "Take rough user inputs and transform them into beautifully formatted emails. "
        "Do not include any chat filler, explanations, or meta-commentary. "
        "Provide only the Subject line and the structured email Body."
    )
    
    user_prompt = f"""
    Please convert the following rough notes into a structured email draft.
    Target Tone: {tone}
    Rough Notes: {rough_notes}
    """  

    try:
        response = client.models.generate_content(
            model='gemini-3.5-flash',
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7 
            )
        )
        return response.text
        
    except Exception as e:
        print(f" -> Raw System Message details: {str(e)}")
        return f"Error connecting to AI Assistant: {str(e)}"

if __name__ == "__main__":
    
    sample_notes = "tell john i cant make the 3pm meeting. stuck in traffic. reschedule for monday morning?"
    selected_tone = "Professional Corporate"
    
    print(f"Inputs:\n[Notes]: {sample_notes}\n[Tone]: {selected_tone}\n")
    
    result = draft_email(sample_notes, selected_tone)
    print(result)
