from flask import Flask, render_template, request, jsonify
import openai
import os
from config import OPENAI_API_KEY

# Initialize Flask app
app = Flask(__name__)

# Securely load OpenAI API key: prefer environment variable, fallback to config.py
# For beginners: 
# 1. Get your free OpenAI API key from https://platform.openai.com/account/api-keys
# 2. Option A (recommended for security): Set environment variable
#    - macOS/Linux: export OPENAI_API_KEY="sk-your-real-key-here"
#    - Windows: set OPENAI_API_KEY=sk-your-real-key-here
# 3. Option B: Edit config.py and replace the placeholder string with your key
# Note: Never commit real keys to version control; use env vars in production
api_key = os.getenv('OPENAI_API_KEY') or OPENAI_API_KEY
openai.api_key = api_key

def get_bot_response(message):
    """
    Function to get response from OpenAI GPT model for study-related questions.
    For beginners: This function calls the OpenAI API to generate AI responses.
    It uses the ChatCompletion endpoint with GPT-3.5-turbo model.
    """
    # Check if API key is configured (handles missing or placeholder key)
    if not api_key or api_key == "your-openai-api-key-here":
        # Demo mode: Return a mock response for testing without API key
        # In production, set a real key to enable full AI functionality
        demo_map = {
            "python": "EduBot demo: Python is a high-level programming language known for its simplicity and readability. It's widely used in web development, data science, and automation.",
            "photosynthesis": "EduBot demo: Photosynthesis is the process by which plants convert light energy into chemical energy stored in glucose. It occurs in chloroplasts using chlorophyll.",
            "plant": "EduBot demo: Photosynthesis is the process by which plants convert light energy into chemical energy stored in glucose. It occurs in chloroplasts using chlorophyll.",
            "water cycle": "EduBot demo: The water cycle involves evaporation, condensation, precipitation, and collection. It's essential for distributing water on Earth.",
            "evaporation": "EduBot demo: The water cycle involves evaporation, condensation, precipitation, and collection. It's essential for distributing water on Earth.",
            "calculus": "EduBot demo: Calculus is the mathematical study of continuous change, including limits, derivatives, and integrals. It's foundational for physics and engineering.",
            "derivative": "EduBot demo: Calculus is the mathematical study of continuous change, including limits, derivatives, and integrals. It's foundational for physics and engineering.",
            "algebra": "EduBot demo: Algebra is a branch of mathematics dealing with symbols and rules for manipulating those symbols to solve equations and understand relationships.",
            "math": "EduBot demo: Mathematics is the study of numbers, shapes, patterns, and logical reasoning. It includes branches like algebra, geometry, and calculus.",
            "geometry": "EduBot demo: Geometry is the branch of mathematics concerned with the properties and relations of points, lines, surfaces, and solids.",
            "periodic table": "EduBot demo: The periodic table organizes elements by atomic number and properties. Groups show similar characteristics, like alkali metals in group 1.",
            "element": "EduBot demo: The periodic table organizes elements by atomic number and properties. Groups show similar characteristics, like alkali metals in group 1.",
            "chemistry": "EduBot demo: Chemistry is the scientific study of matter, its properties, composition, and the changes it undergoes during reactions.",
            "atom": "EduBot demo: An atom is the basic unit of matter, consisting of protons, neutrons, and electrons. It forms the building blocks of elements.",
            "world war": "EduBot demo: World War II lasted from 1939 to 1945 and involved major global powers. Key events include Pearl Harbor and D-Day.",
            "wwii": "EduBot demo: World War II lasted from 1939 to 1945 and involved major global powers. Key events include Pearl Harbor and D-Day.",
            "history": "EduBot demo: World War II lasted from 1939 to 1945 and involved major global powers. Key events include Pearl Harbor and D-Day.",
            "heart": "EduBot demo: The heart is a muscular organ that pumps blood throughout the body. It has four chambers: two atria and two ventricles.",
            "biology": "EduBot demo: The heart is a muscular organ that pumps blood throughout the body. It has four chambers: two atria and two ventricles.",
            "dna": "EduBot demo: DNA (deoxyribonucleic acid) is the molecule that carries genetic information in living organisms, forming a double helix structure.",
            "shakespeare": "EduBot demo: Shakespeare was an English playwright from the late 16th century, famous for works like Romeo and Juliet and Hamlet.",
            "literature": "EduBot demo: Shakespeare was an English playwright from the late 16th century, famous for works like Romeo and Juliet and Hamlet.",
            "poetry": "EduBot demo: Poetry is a form of literature that uses aesthetic and rhythmic qualities of language to evoke meanings beyond the literal.",
            "gravity": "EduBot demo: Gravity is the force that attracts objects toward each other. Newton's law states F = G(m1 m2)/r^2.",
            "physics": "EduBot demo: Gravity is the force that attracts objects toward each other. Newton's law states F = G(m1 m2)/r^2.",
            "french revolution": "EduBot demo: The French Revolution began in 1789, leading to the end of absolute monarchy and the rise of democracy in France.",
            "revolution": "EduBot demo: The French Revolution began in 1789, leading to the end of absolute monarchy and the rise of democracy in France.",
            "geography": "EduBot demo: Geography is the study of Earth's landscapes, environments, and the relationships between people and their environments.",
            "continent": "EduBot demo: A continent is one of the seven large landmasses on Earth: Africa, Antarctica, Asia, Europe, North America, Australia, and South America.",
            "climate": "EduBot demo: Climate refers to the long-term patterns of temperature, humidity, wind, and precipitation in a region.",
            "economy": "EduBot demo: Economics is the study of how societies allocate scarce resources to produce goods and services.",
            "democracy": "EduBot demo: Democracy is a system of government where the people have the power, usually through elected representatives."
        }
        # Simple keyword matching for demo - using dict for easy maintenance and no index errors
        message_lower = message.lower()
        for keyword, response in demo_map.items():
            if keyword in message_lower:
                return response
        # Fallback to a general educational tip for unmatched queries
        return "EduBot demo: For study help, try asking about specific topics like Python, photosynthesis, history, or physics. Set your OpenAI API key for full AI responses!"
    
    try:
        # Create chat completion with system prompt for EduBot role
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # Cost-effective model for chat; upgrade to gpt-4 for better quality
            messages=[
                {"role": "system", "content": "You are EduBot, an AI tutor that helps students with study questions. Provide helpful, accurate, and concise answers."},
                {"role": "user", "content": message}
            ],
            max_tokens=150,  # Limit response length for efficiency; adjust as needed
            temperature=0.7  # Controls creativity; lower for more factual responses
        )
        # Extract the AI's reply from the response
        return response.choices[0].message.content.strip()
    except openai.error.AuthenticationError:
        # Specific handling for invalid API key
        return "Invalid OpenAI API key. Please check your key in config.py or environment variable."
    except Exception as e:
        # General error handling (network, rate limits, etc.)
        return f"Sorry, I encountered an error while connecting to the AI service: {str(e)}. Please try again later."

@app.route('/')
def index():
    """
    Route to serve the main chat page.
    """
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """
    Route to handle chat messages.
    Expects JSON payload: {"message": "..."}
    Returns JSON: {"response": "..."} or {"error": "..."}
    """
    data = request.get_json()
    message = data.get('message', '')
    if not message:
        return jsonify({'error': 'No message provided'}), 400
    response = get_bot_response(message)
    return jsonify({'response': response})

if __name__ == '__main__':
    print("Starting EduBot server...")
    print("Access the chat at: http://127.0.0.1:5001 or http://localhost:5001")
    app.run(host='0.0.0.0', port=5001, debug=True)
