import speech_recognition as sr
import pyttsx3
import datetime
import time
import webbrowser
import os
import pywhatkit
import pyjokes
import wikipedia

engine = pyttsx3.init()
engine.setProperty("rate", 145)
listener = sr.Recognizer()
tasks = []




def speak(text):
    print("Assistant", text)
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.3)
def listen():
    with sr.Microphone() as source:
        listener.adjust_for_ambient_noise(source, duration=0.4)
        audio = listener.listen(source)
    try:
        command = listener.recognize_google(audio)
        print("User: ",command)
        return command.lower()
    except:
        return ""
def add_task(task):
    tasks.append(task)
    return "Task Added Successfully."
def list_tasks():
    if not tasks:
        return "You have no tasks."
    return "Your tasks are: "+", ".join(tasks)
def clear_tasks():
    tasks.clear()
    return "All tasks cleared."
def generate_reply(command):
    if "exit" in command or "stop" in command:
        speak("Session Terminated.Have a productive day.")
        exit()
    if "time" in command:
        return datetime.datetime.now().strftime("The current time is %I:%M %p")
    if "date" in command:
        return datetime.datetime.now().strftime("Today's date is %B %d, %Y")
    
    if "add task" in command:
        task = command.replace("add task", "").strip()
        if task:
            return add_task(task)
        return "Please say the task name"
        
    if "list tasks" in command:
        return list_tasks()
    
    if "clear tasks" in command:
        return clear_tasks()
    
    if "search" in command:
        query = command.replace("search", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return f"Searching for {query}"
        return "Please say what you want to search."
    
    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening youtube"
    
    if "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening google"
    
    if "search for" in command:
        query = command.replace("search for", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return f"Searching for {query}"
        return "Please say what you want to search."
    
    if "play" in command:
        song = command.replace("play", "").strip()
        if song:
            pywhatkit.playonyt(song)
            return f"Playing {song}"
        return "Please say the song name"
    
    if "joke" in command:
        joke = pyjokes.get_joke()
        return joke
    
    if "tell me about" in command:
        topic = command.replace("tell me about", "").strip()
        if topic:
            try:
                summary = wikipedia.summary(topic, sentences=2)
                return summary
            except:
                return "Sorry, I couldn't find information about that."
        return "Please say the topic"
    
    if "open notepad" in command:
        os.startfile("notepad.exe")
        return "Opening Notepad"
    
    if "open calculator" in command:
        os.startfile("calc.exe")
        return "Opening Calculator"
    
    return "Command not recognized. Please try again."

def main():
    speak("Smart assistant is ready.Awaiting your command.")
    while True:
        command = listen()
        if command:
            reply = generate_reply(command)
            speak(reply)
            
if __name__ == "__main__":
    main()
        
        
        
        
        