import os

import streamlit as st
import youtube_transcript_api
from click import prompt

from dotenv import load_dotenv
load_dotenv()
import google.genai as genai
from youtube_transcript_api import YouTubeTranscriptApi
import io

client = genai.Client(api_key=os.getenv('GEN_API_KEY'))

def generate_content(prompt,transcript):
    response = client.models.generate_content(
        model='gemini-3.1-pro-preview',
        contents=[prompt,transcript]
    )
    return response.text

def generate_transcript(video_url):
    try:
        video_id = video_url.split("v=")[1].split("&")[0]

        transcript_text = YouTubeTranscriptApi.get_transcript(video_id, languages=['en'])

        transcript = " ".join([t['text'] for t in transcript_text])

        return transcript

    except Exception as e:
        return f"Error: {str(e)}"

prompt=""" 
You are an expert YouTube transcript summarizer.

Your task is to read the provided transcript and generate a clear, concise, and well-structured summary.

Guidelines:
1. Capture the main ideas and key points.
2. Ignore filler words, repetitions, and irrelevant details.
3. Keep the summary easy to understand.
4. Use bullet points if multiple ideas are present.
5. If the transcript is long, provide a short overview followed by key highlights.
6. Maintain the original meaning without adding new information.

Transcript:
{transcript}
"""


st.title("YouTube Transcripts")
st.header("YouTube Transcripts")
input = st.text_input("Enter YouTube Video URL")

submit = st.button("Tell me YouTube Transcripts")
if submit:
    transcript = generate_transcript(input)
    result = generate_content(prompt,transcript)
    st.success(result)
    st.subheader("YouTube Transcripts is....")
    st.write(result)





