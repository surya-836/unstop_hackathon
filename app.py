import os
import google.generativeai as genai
from dotenv import load_dotenv
from flask import Flask, request, jsonify

# Load environment variables from the .env file
load_dotenv()

# Configure the Gemini API with your key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Create a Flask web app instance
app = Flask(__name__)

def get_llm_response(prompt):
    # (Your get_llm_response function remains the same)
    try:
        model = genai.GenerativeModel('models/gemini-1.5-flash-latest')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"An error occurred: {e}"

@app.route('/run_llm', methods=['POST'])
def run_llm_api():
    data = request.get_json()
    user_prompt = data.get('prompt', 'Tell me a fun fact about the planet Jupiter.')
    
    bot_response = get_llm_response(user_prompt)
    
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)