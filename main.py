import sys
import speech_recognition as sr

import time

# library which contains all the urls
import linkLibrary

# librray to open the links
import webbrowser

# do install pyaudio to use the microphone
# pip install pyaudio

# import the text to speech module
import pyttsx3

# import requests library to make HTTP requests (used for fetching news)
import requests


from openai import OpenAI


# recognizer is class that has all the required speech fucntions
speechObj = sr.Recognizer()

# we need to initialize the text to speech module
ttsx = pyttsx3.init()

# api key for news
newsAPI = "40cfc94e4cca4b1e911e3aa6219965e9"

# cohere ai
import cohere

# API key 
cohereAPI = "0i43qyhgq9Teb20ONPzBOxLE7sCoCfqCz5Sdk2CZ"
co = cohere.Client(cohereAPI)


def listen_for_wake_word():
    with sr.Microphone() as source:
        speechObj.adjust_for_ambient_noise(source, duration=0.3)
        print("Waiting for wake word...")

        try:
            audio = speechObj.listen(source, timeout=5, phrase_time_limit=3)
            text = speechObj.recognize_google(audio).lower()
            print(text)
            if  any(word in text.lower() for word in ["hey jarvis","hello","hello jarvis"]) :
                speak("Hey boss")
                time.sleep(1)  # Allow pause before listening again
                return True
        except:
            pass
    return False



def ListenForCommand():
    with sr.Microphone() as source:
        speechObj.adjust_for_ambient_noise(source, duration=0.3)
    
        print("Jarvis Listening...")
    
        try:
            audio = speechObj.listen(source , timeout = 5 , phrase_time_limit=4)
            # timeout=3: How long to wait for the user to start speaking.
            # phrase_time_limit=5: Max duration to record the speech.

            text = speechObj.recognize_google(audio)
            if text.lower() == "whatsapp":
                text = "what's up"
            print(text)
            processCommands(text)
            return text
        except sr.UnknownValueError:
            displaytext("Could not understand the audio")
        except sr.RequestError as e:
            displaytext(f"Request failed: {e} ")
        except Exception as e:
            displaytext(f"Error: {e} ")


def speak(text):
    displaytext(text)
    ttsx = pyttsx3.init()  # re-initialize inside the function due to bug which makes it skip words
    ttsx.setProperty("rate", 150)  # optional: slower rate for clarity
    ttsx.say(text)
    ttsx.runAndWait()

    # this is to prevent the main loop to call the listen() immediately after say()
    time.sleep(0.5)  # short pause if needed


def displaytext(text):
    print(f"Jarvis Speaking : ",text)



def processCommands(Command):
    # if(Command.lower() in ["whatsup" ,"what's up","whatsapp"]):
    #      speak("Nothing  ,  much what about you")
    if("stop" in Command.lower()):
                speak("okay   .")
                exit()

    
    # this section opens the urls
    elif("open" in Command.lower()):
        fetchlink = Command.lower().split(" ")[-1]
        reqLink=linkLibrary.links[fetchlink] 
        if reqLink:
            webbrowser.open(reqLink)
        else:
            speak("I couldn't find that link.")
    elif("play" in Command.lower()):
        fetchlink = Command.lower().split(" ")[-1]
        if(fetchlink in ["fossil","fossils"]):
            for i in range(1,3):
                print("joy rock!!\n")
        reqLink=linkLibrary.links[fetchlink]
        if reqLink:
            webbrowser.open(reqLink)
        else:
            speak("I couldn't find that link.")

    # reads the news
    elif("news" in Command.lower()):
            r=requests.get(f"https://newsapi.org/v2/everything?q=keyword&apiKey={newsAPI}")

            # Convert response to JSON
            data = r.json()

            # Extract only the 'articles'
            articles = data.get("articles", [])

            # Print each article's title and URL
            for i, article in enumerate(articles, start=1):
                news = str(f"{i}. {article['title']}")
                if i == 10:
                    break
                speak(news)

    else:
        try:
            response = co.generate(
                model='command',
                prompt=Command,
                max_tokens=150
            )
            reply = response.generations[0].text.strip()
            speak(reply)
        except Exception as e:
            speak("Sorry, I couldn't reach Cohere right now.")
            print("Cohere Error:", e)




if __name__ == "__main__":
    speak("INITIALIZING JARVIS")
    speak("JARVIS is now online!!")
    while(True):
        if listen_for_wake_word():
            start_time=time.time()
            while time.time()-start_time<20:
                ListenForCommand()
        else:
            time.sleep(2)        
