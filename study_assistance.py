from google import genai
from dotenv import load_dotenv
import os

# load api key from env file
load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')


# initialize the gemini ai client:

client = genai.Client(api_key = api_key)

#example : it serves as a messenger between and we as a waiter don't want enter the privacy(kitchen).

def study_assistance(user_prompt):
    response = client.models.generate_content(
        model = "gemini-2.5-flash",
        contents=user_prompt
    ) 
    return response.text

#user_question

question = "explain me about the dynamics of future software jobs?"
output = study_assistance(question)
print(output)