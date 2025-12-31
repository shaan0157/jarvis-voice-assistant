import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import random
import pyautogui
import pyjokes
import time

# ===================== VOICE ENGINE =====================
engine = pyttsx3.init()
voices = engine.getProperty('voices')

for voice in voices:
    if "David" in voice.name:
        engine.setProperty('voice', voice.id)
        break

engine.setProperty('rate', 180)
engine.setProperty('volume', 1)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# ===================== WISH =====================
def wishme():
    hour = datetime.datetime.now().hour

    if 4 <= hour < 12:
        greeting = "Good morning"
    elif 12 <= hour < 16:
        greeting = "Good afternoon"
    elif 16 <= hour < 24:
        greeting = "Good evening"
    else:
        greeting = "Good night"

    speak(f"Welcome back Shaan. {greeting}. Jarvis at your service.")

# ===================== TIME =====================
def tell_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {now}")

# ===================== DATE =====================
def tell_date():
    today = datetime.datetime.now()
    speak(f"Today's date is {today.day} {today.strftime('%B')} {today.year}")

# ===================== TAKE COMMAND =====================
def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print("You said:", query)
        return query.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""

# ===================== SCREENSHOT =====================
def screenshot():
    folder = os.path.join(os.path.expanduser("~"), "Pictures", "JarvisScreenshots")
    os.makedirs(folder, exist_ok=True)

    path = os.path.join(folder, f"screenshot_{int(time.time())}.png")
    pyautogui.screenshot(path)
    speak("Screenshot taken")

# ===================== MUSIC =====================
def play_music():
    music_dir = os.path.expanduser("~/Music")
    if not os.path.exists(music_dir):
        speak("Music folder not found")
        return

    songs = os.listdir(music_dir)
    if songs:
        os.startfile(os.path.join(music_dir, random.choice(songs)))
        speak("Playing music")
    else:
        speak("No songs found")

# ===================== MAIN =====================
if __name__ == "__main__":

    wishme()

    running = True
    while running:
        query = takecommand()

        if not query:
            continue

        if "time" in query:
            tell_time()

        elif "date" in query:
            tell_date()

        elif "wikipedia" in query:
            speak("Searching Wikipedia")
            result = wikipedia.summary(query.replace("wikipedia", ""), sentences=2)
            speak(result)

        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "open whatsapp" in query:
            speak("Opening WhatsApp")
            webbrowser.open("https://web.whatsapp.com")

        elif "play music" in query:
            play_music()

        elif "screenshot" in query:
            screenshot()

        elif "joke" in query:
            speak(pyjokes.get_joke())

        elif "shutdown" in query:
            speak("Shutting down the system. Goodbye!")
            time.sleep(1)
            os.system("shutdown /s /f /t 1")
            break

        elif "restart" in query:
            speak("Restarting the system. Please wait!")
            time.sleep(1)
            os.system("shutdown /r /f /t 1")
            break

        elif "offline" in query or "exit" in query:
            speak("Have a good day!")
            time.sleep(2)
            running = False
