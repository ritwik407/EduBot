import streamlit as st
import openai
import os

# Set page config
st.set_page_config(page_title="EduBot - AI Study Assistant", page_icon="📚")

# Title and description
st.title("EduBot - AI Study Assistant")
st.write("Ask me study-related questions and I'll help you learn!")

# Check for API key
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    st.info("Demo mode active — connect OpenAI API for real responses.")
else:
    # Set OpenAI API key
    openai.api_key = api_key

# Function to get bot response (similar to Flask app)
def get_bot_response(message):
    if not message.strip():
        return "Please enter a valid question."

    # Check if API key is configured
    if not api_key:
        # Demo mode: Return a mock response for testing without API key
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
        return "Invalid OpenAI API key. Please check your key."
    except Exception as e:
        # General error handling (network, rate limits, etc.)
        return f"Sorry, I encountered an error while connecting to the AI service: {str(e)}. Please try again later."

# Chat input
user_input = st.chat_input("Ask a study-related question...")

if user_input:
    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Get and display bot response
    with st.chat_message("assistant"):
        response = get_bot_response(user_input)
        st.write(response)
