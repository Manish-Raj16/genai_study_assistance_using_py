 AI Study Assistant — Powered by Google Gemini

A lightweight Python-based AI study assistant that answers any academic or career question using Google's Gemini 2.5 Flash model.


🚀 Demo
bash$ python study_assistant.py

Q: Explain me about the dynamics of future software jobs?

→ The future of software jobs is shifting toward AI-augmented development...

✨ Features:
🤖 Powered by Google Gemini 2.5 Flash (fast & cost-efficient)
📚 Ask anything — career advice, concepts, code explanations
🔐 Secure API key management via .env file
🧩 Clean, modular function design — easy to extend
⚡ Minimal setup — runs in under a minute

🛠️ Tech Stack
ToolPurposePython 3.xCore languagegoogle-genaiGemini AI SDKpython-dotenvEnvironment variable managementGemini 2.5 FlashAI model
📁 Project Structure
genai_study_assistance_using_py/
│
├── study_assistant.py   
├── .env                 
├── .gitignore           
└── README.md

⚙️ Setup & Installation
1. Clone the repository
bashgit clone https://github.com/Manish-Raj16/genai_study_assistance_using_py.git
cd genai_study_assistance_using_py
2. Install dependencies
bashpip install google-genai python-dotenv
3. Get your Gemini API Key

Go to Google AI Studio
Create a new API key

4. Create your .env file
GEMINI_API_KEY=your_api_key_here
5. Run it!
bashpython study_assistant.py
🔒 Security Note
Never commit your .env file! Already handled in .gitignore:
.env
venv/
__pycache__/
*.pyc
🗺️ Roadmap

 Add interactive CLI input loop
 Support multi-turn conversations
 Add subject-specific modes (Math, CS, History)
 Build a simple web UI with Streamlit

📄 License
MIT License © 2026 Manish Raj
🙋‍♂️ Author
Manish Raj

GitHub: @Manish-Raj16
If you found this useful, give it a star⭐!
