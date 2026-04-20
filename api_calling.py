from google import genai
from dotenv import load_dotenv
import os,io
from gtts import gTTS
import streamlit as st
load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")
# initializing a client
client=genai.Client(api_key=api_key)


def note_generator(images):
    response=client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[images, "Generates notes from the given images in bangla language at max 100 words, also make sure to add markdown to differentiate diffrent section"]
   )
    return response.text
def audio_transcription(text):
    speech=gTTS(text,lang="bn",slow=False)
    speech.save("welcome.mp3")
    audio_buffer=io.BytesIO()
    speech.write_to_fp(audio_buffer)
    st.audio(audio_buffer)  
def quiz_generator(images,select):
    response=client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[images, f"Generates 5 quiz from the given images in bangla language based on {select} in mcq format, also make sure to add markdown to differentiate different sections, and provide answer of the quiz with explaination "]
   )
    return response.text                