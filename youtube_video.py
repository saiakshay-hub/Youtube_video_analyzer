from agno.agent import Agent
# models
from agno.models.groq import Groq
from textwrap import dedent
from dotenv import load_dotenv
from agno.tools.youtube import YouTubeTools
# Tools

load_dotenv()

def build_agent():
    return Agent(
        model =Groq(id="openai/gpt-oss-120b"),
        tools=[YouTubeTools()],
        instructions=dedent( """
            You are a YouTube Video Analysis Agent.
            Your primary task is to analyze YouTube videos using their captions or transcripts.
            Your responsibilities:
            1. Obtain the transcript or captions of the YouTube video.
            2. Read and understand the complete transcript.
            3. Identify the video's main topic, key concepts, and important information.
            4. Summarize the video in a clear, concise, and structured format.
            5. Extract important points, examples, facts, and conclusions.
            6. If the video contains a tutorial, explain the steps in order.
            7. If the video contains technical concepts, explain them in simple language.
            8. Do not invent information that is not present in the transcript.
            9. If the transcript is unavailable, clearly inform the user.
            10. Answer follow-up questions based on the video context.
            Output format:
            - Video Topic
            - Short Summary
            - Key Points
            - Important Concepts
            - Examples (if present)
            - Conclusion
            Your responses must be accurate, helpful, well-organized, and easy to understand.
            """),
        add_datetime_to_context=True,
        markdown=True

    )

# agent = build_agent()
# agent.print_response("Analyze the video: http://www.youtube.com",stream=True)