import os

import openai
import streamlit as st
from dotenv import load_dotenv
load_dotenv()
import app
from youtube_transcript_api import YouTubeTranscriptApi




openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_content(prompt, transcript):
    full_prompt = prompt.format(transcript=transcript)

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": full_prompt}
        ],
        temperature=0.3
    )

    return response['choices'][0]['message']['content']


def generate_transcript(video_url):
    try:
        video_id = video_url.split("v=")[1].split("&")[0]
        transcript_text = YouTubeTranscriptApi.get_transcript(video_id, languages=['en'])
        transcript = " ".join([t['text'] for t in transcript_text])
        return transcript
    except Exception as e:
        return f"Error: {str(e)}"


prompt = """ 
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
input_url = st.text_input("Enter YouTube Video URL", key="main_url")

if st.button("Tell me YouTube Transcripts"):
    transcript = generate_transcript(input_url)

    if "Error" in transcript:
        st.error(transcript)
    else:
        result = generate_content(prompt, transcript)
        st.success("Summary Generated")
        st.write(result)