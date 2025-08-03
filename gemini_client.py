import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

def configure_gemini():
    """
    Configures the Gemini API with the key from environment variables.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Please set it in your .env file.")
    
    genai.configure(api_key=api_key)
    print("Gemini API configured successfully.")

def get_gemini_response(prompt):
    """
    Sends a prompt to the Gemini API and gets a response.

    Args:
        prompt (str): The prompt to send to the model.

    Returns:
        str: The text response from the model, or an error message.
    """
    try:
        # Initialize the model. You can change 'gemini-pro' to other models if needed.
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # Generate the content
        response = model.generate_content(prompt)
        
        # Return the text part of the response
        return response.text
    except Exception as e:
        # Handle potential errors, such as API connection issues or configuration problems.
        print(f"An error occurred while calling the Gemini API: {e}")
        return f"Error: {e}"

# Configure the API when the module is loaded.
configure_gemini()