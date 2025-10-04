# EduBot - AI Study Assistant

EduBot is an AI-powered chatbot built with Python and Flask that helps students with study-related questions using OpenAI's GPT model.

## Features

- Clean, professional chat interface
- Asynchronous messaging without page reload
- Powered by OpenAI GPT-3.5-turbo
- Responsive design

## Setup

1. Clone the repository:
   ```
   git clone <repository-url>
   cd edubot
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up OpenAI API key (securely):
   - **Recommended**: Set the `OPENAI_API_KEY` environment variable with your actual OpenAI API key from https://platform.openai.com/account/api-keys.
     - On macOS/Linux: `export OPENAI_API_KEY="sk-your-actual-key-here"`
     - On Windows: `set OPENAI_API_KEY=sk-your-actual-key-here`
   - **Alternative**: Open `config.py` and replace `"your-openai-api-key-here"` with your actual key (less secure for production).
   - The app prefers the environment variable for security.

4. Run locally:
   ```
   python app.py
   ```
   - Open http://localhost:5000 in your browser

## Deployment

### Heroku

1. Create a Heroku app
2. Set environment variable: `heroku config:set OPENAI_API_KEY=sk-your-actual-key-here`
3. Deploy using Heroku CLI or Git

### IBM Cloud Foundry

1. Login to IBM Cloud
2. Push the app: `cf push`
3. Set environment variable: `cf set-env <app-name> OPENAI_API_KEY sk-your-actual-key-here`

## Project Structure

- `app.py`: Main Flask application
- `config.py`: Configuration file for API keys
- `templates/index.html`: Chat UI template
- `static/css/styles.css`: Styles for the chat interface
- `static/js/script.js`: JavaScript for async messaging
- `requirements.txt`: Python dependencies
- `Procfile`: For deployment

## License

MIT License
