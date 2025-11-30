import os
import random
import time
import io # Import io for byte handling
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from gtts import gTTS # Import Google Text-to-Speech
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

app = Flask(__name__, template_folder='templates', static_folder='static')

# --- Gemini API Configuration ---
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("API_KEY environment variable not set.")

genai.configure(api_key=API_KEY)

# We only need the text model. 
# Standard Gemini models cannot output raw Audio bytes via generate_content.
text_model = genai.GenerativeModel(model_name='gemini-2.5-flash') 

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/dub', methods=['POST'])
def dub_video():
    try:
        data = request.get_json()
        transcript = data.get('transcript')
        target_language_name = data.get('targetLanguageName')

        if not transcript or not target_language_name:
            return jsonify({'error': 'Missing transcript or target language.'}), 400

        # --- STEP 1: TRANSLATION (Gemini) ---
        # We ask Gemini for JSON output containing the translated text AND the language code (needed for TTS)
        translation_prompt = f"""
        You are a professional translator. 
        1. Translate the following text to {target_language_name}.
        2. Provide the ISO 639-1 language code for {target_language_name} (e.g., 'es' for Spanish, 'fr' for French).
        
        Input Text: "{transcript}"
        
        Return strictly JSON using this schema:
        {{
            "translated_text": "The translated string here",
            "lang_code": "es"
        }}
        """
        
        # Configure Gemini to return JSON (This is the correct usage of response_mime_type)
        translated_response = text_model.generate_content(
            translation_prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        
        # Parse the JSON response
        result = json.loads(translated_response.text)
        translated_text = result.get('translated_text')
        lang_code = result.get('lang_code', 'en') # Default to English if fails

        # --- STEP 2: SPEECH GENERATION (gTTS) ---
        # Gemini generates text; gTTS converts it to Audio
        tts = gTTS(text=translated_text, lang=lang_code)
        
        # Write audio to an in-memory byte file
        audio_fp = io.BytesIO()
        tts.write_to_fp(audio_fp)
        audio_fp.seek(0) # Reset pointer to start of file

        # Return the audio bytes to the frontend
        return audio_fp.read(), 200, {'Content-Type': 'audio/mp3'}

    except Exception as e:
        print(f"An error occurred in /api/dub: {e}")
        return jsonify({'error': str(e)}), 500

# ... (Keep your fetch-transcript route as is) ...
@app.route('/api/fetch-transcript', methods=['POST'])
def fetch_transcript():
    # ... (Existing code) ...
    time.sleep(1.5)
    if random.random() > 0.1:
        mock_transcript = "Hello and welcome to our video. Today, we're diving deep into the world of artificial intelligence."
        return jsonify({'transcript': mock_transcript})
    else:
        return jsonify({'error': 'Failed to fetch transcript.'}), 404

if __name__ == '__main__':
    app.run(debug=True)