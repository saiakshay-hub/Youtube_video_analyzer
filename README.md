YouTube Video Analyzer AI Agent 🎥🤖
deployed link: https://saiakshay-hub-youtube-video-analyzer-ui-qrw4ew.streamlit.app/
A Python-based AI agent that analyzes YouTube videos using their captions or transcripts. Enter a YouTube video URL in the Streamlit interface and receive a concise, structured summary of the video's content, key points, concepts, examples, and conclusions.
Features
- Analyze YouTube videos using captions/transcripts.
- Identify the video's main topic and key concepts.
- Generate a clear, concise summary.
- Extract important points, facts, examples, and conclusions.
- Explain technical concepts in simple language.
- Present tutorial steps in order when applicable.
- Ask follow-up questions based on the video context.
- Streamlit interface for entering a video URL and viewing the analysis.
Tech Stack
- Python
- Streamlit — web interface
- Agno — AI agent framework
- Groq API — LLM inference
- YouTubeTools — YouTube transcript/caption retrieval
- python-dotenv — loading environment variables
How It Works
1. Enter a YouTube video URL in the Streamlit app.
2. Click Analyze.
3. The agent uses the YouTube tools to retrieve the video's captions or transcript.
4. The Groq-hosted model analyzes the transcript according to the agent instructions.
5. The app displays the generated analysis.
Analysis Output
The agent is instructed to organize its response into:
- Video Topic
- Short Summary
- Key Points
- Important Concepts
- Examples (if present)
- Conclusion
The agent should not invent information absent from the transcript. If captions or a transcript cannot be retrieved, it should clearly inform the user.
Project Structure
ai_agent/
├── youtube_video.py   # Builds and configures the YouTube analysis agent
├── ui.py             # Streamlit application/interface
├── .env              # API credentials (not committed to Git)
└── README.md

Adjust the project structure above if your actual repository contains additional or differently named files.
Setup and Run
1. Clone the repository
git clone <your-repository-url>
cd <your-project-folder>
2. Create and activate a virtual environment (recommended)
python -m venv .venv
Windows PowerShell:
.venv\Scripts\Activate.ps1
3. Install dependencies
Install the packages used by the project. Depending on the exact versions and imports in your files, the list may include:
pip install streamlit agno groq python-dotenv
If your project uses a different package name/version for the YouTube tools, install the package required by your YouTubeTools import. You can also add all verified dependencies to a requirements.txt file and install with:
pip install -r requirements.txt
4. Configure the Groq API key
Create a .env file in the project directory and add your API key:
GROQ_API_KEY=your_groq_api_key_here
Do not commit your .env file or expose your API key publicly. Add .env to .gitignore.
5. Run the application
From the folder containing ui.py, run:
streamlit run ui.py
Streamlit will open the application in your browser. Paste a YouTube video URL and click Analyze.
Groq API Key Note
This project currently uses a Groq API key that may be temporary and expire after approximately 7 days. If the key expires or stops working, create or obtain a replacement key and update the GROQ_API_KEY value in your local .env file. The application may not work until a valid API key is configured.

The seven-day expiration applies to the temporary key used for this project, not necessarily to Groq API keys in general.
Limitations
- Analysis depends on captions/transcripts being available and retrievable for the video.
- Videos without accessible captions/transcripts may not be analyzable.
- The accuracy and detail of the analysis depend on transcript quality and the model's output.
- A valid Groq API key and internet connection are required.
- The current project analyzes transcript text; it does not directly interpret the video's visual frames.
Future Improvements
- Add transcript language selection and translation.
- Add timestamps for important topics when supported by the transcript.
- Add downloadable summaries (PDF or Markdown).
- Improve error handling for invalid URLs and unavailable transcripts.
- Add chat-based follow-up questions and conversation history.
- Support more detailed chapter/topic breakdowns.
Disclaimer
This is an educational AI project. AI-generated summaries may omit or misinterpret details. Refer to the original video for complete context.