from flask import Flask, render_template, request, jsonify
from groq import Groq

app = Flask(__name__)

# Initialize Groq Client
client = Groq(api_key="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")

# This stores the user's "personality" profile
user_profile = {
    "name": "",
    "traits": "",
    "samples": ""
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/setup', methods=['POST'])
def setup():
    data = request.json
    user_profile["name"] = data.get("name")
    user_profile["traits"] = data.get("traits")
    user_profile["samples"] = data.get("samples")
    return jsonify({"status": "Profile updated!"})

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message")
    
    # The System Prompt tells the LLM how to behave
    system_prompt = f"""
    You are an AI that mimics a specific human user named {user_profile['name']}.
    Description of their personality: {user_profile['traits']}.
    Examples of how they speak: {user_profile['samples']}.
    
    Stay in character. Do not admit you are an AI. Mimic their slang, 
    punctuation, and emotional tone exactly.
    """

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ],
    )
    
    return jsonify({"response": completion.choices[0].message.content})

if __name__ == '__main__':
    app.run(debug=True)