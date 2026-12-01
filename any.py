import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty("voices")
for i, voice in enumerate(voices):
    print(i, voice.name, voice.id)

engine.say("Hello, this is a test.")
engine.runAndWait()