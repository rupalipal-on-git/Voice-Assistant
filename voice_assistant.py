
import os
import datetime
import webbrowser

import pyttsx3
import speech_recognition as sr
import wikipedia


# Initialize voice engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')

if voices:
    engine.setProperty('voice', voices[1 if len(voices) > 1 else 0].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")

    speak("Hello Master, I am Hommie, your personal desktop assistant.")


def takeCommand():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.pause_threshold = 1
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source)

        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print("User said:", query)
        return query.lower()

    except sr.UnknownValueError:
        print("Could not understand. Please try again.")
        return ""

    except sr.RequestError:
        print("Speech recognition service unavailable.")
        return ""

    except (OSError, AttributeError):
        print("Microphone not available.")
        return ""


def runAssistant():
    wishMe()

    while True:
        query = takeCommand()

        if not query:
            continue

        if 'wikipedia' in query:
            search_query = query.replace("wikipedia", "").strip()

            if not search_query:
                speak("Please tell me what to search.")
                continue

            try:
                speak("Searching Wikipedia")
                results = wikipedia.summary(search_query, sentences=2)
                print(results)
                speak("According to Wikipedia")
                speak(results)

            except wikipedia.exceptions.DisambiguationError:
                speak("Please be more specific.")

            except wikipedia.exceptions.PageError:
                speak("No Wikipedia page found.")

            except Exception:
                speak("Unable to retrieve information.")

        elif 'open youtube' in query:
            webbrowser.open("https://www.youtube.com")

        elif 'open google' in query:
            webbrowser.open("https://www.google.com")

        elif 'open stackoverflow' in query:
            webbrowser.open("https://stackoverflow.com")

        elif 'the time' in query:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {current_time}")
            print(current_time)

        elif 'open code' in query:
            codepath = r"C:\Users\LENOVO\AppData\Local\Programs\Microsoft VS Code\Code.exe"

            if os.path.exists(codepath):
                os.startfile(codepath)
                speak("Opening Visual Studio Code")
            else:
                speak("Visual Studio Code was not found. Check its installation path.")

        elif any(word in query for word in ['exit', 'stop assistant', 'goodbye']):
            speak("Goodbye Master. Have a nice day!")
            break

        else:
            speak("Sorry, I don't have a command for that yet.")


if __name__ == "__main__":
    runAssistant()

            
            

            
                       


    
    
    