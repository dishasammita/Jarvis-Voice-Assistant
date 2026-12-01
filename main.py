import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from pyexpat.errors import messages
from openai import OpenAI
from gtts import gTTS
import pygame
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "0cba08e8dc944ea19fdaa3e247682111"


def speak(text): 
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')

    # Initialize Pygame mixer
    pygame.mixer.init()

    # Load the MP3 file
    pygame.mixer.music.load('yourfile.mp3')

    # Play the MP3 file
    pygame.mixer.music.play()

    # Keep the program running until the music stops playinh
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")

def aiProcess(command):
    client = OpenAI(api_key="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"
    )

    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages = [
            {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses please"},
            {"role": "user", "content": command}
        ]
    )

    return print(completion.choices[0].message.content)

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().replace("play","").strip()
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif c.lower().startswith("news"):
        print("Fetching news...")

        r = requests.get(
            f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
        )

        if r.status_code == 200:
            # Parse the JSON response
            data = r.json()

            # Extract the headlines
            articles = data.get('articles', [])

            # Print the headlines
            for article in articles:
                speak(article['title'])
    else:
        # Let OpenAI handle the request
        output = aiProcess(c)
        speak(output)
        pass

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        # recognizer = sr.Recognizer()

        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                print("Listening...")
                audio =recognizer.listen(source, timeout=3, phrase_time_limit=3)
            word =recognizer.recognize_google(audio)
            if "jarvis" in word.lower():
                speak("Yes")
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio =recognizer.listen(source)
                    command =recognizer.recognize_google(audio)
                    print("Command: ", command)

                    processCommand(command)
        except Exception as e:
            print("Google error; {0}".format(e))
        