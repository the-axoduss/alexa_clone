import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import random
import requests
import json
import wikipedia
from datetime import datetime, timedelta

# Initialize the speech recognition and text-to-speech engines
recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Set voice properties
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Change index for different voices
engine.setProperty('rate', 150)  # Speed of speech

# Dictionary to store user preferences
user_preferences = {
    'name': None,
    'favorite_color': None,
    'favorite_music': None,
    'favorite_food': None
}

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen for voice commands"""
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio).lower()
        print(f"User said: {query}")
        return query
    except sr.UnknownValueError:
        print("Could not understand audio")
        speak("Sorry, I didn't catch that. Could you repeat?")
        return ""
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        speak("I'm having trouble connecting to the internet.")
        return ""

def get_time():
    """Get current time"""
    time = datetime.datetime.now().strftime("%H:%M:%S")
    return f"The current time is {time}"

def get_date():
    """Get current date"""
    date = datetime.datetime.now().strftime("%A, %B %d, %Y")
    return f"Today is {date}"

def get_day_of_week():
    """Get day of the week"""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return days[datetime.datetime.now().weekday()]

def get_week_info():
    """Get information about the current week"""
    today = datetime.datetime.now()
    start_of_week = today - timedelta(days=today.weekday())
    end_of_week = start_of_week + timedelta(days=6)
    
    return f"This week starts on {start_of_week.strftime('%A, %B %d')} and ends on {end_of_week.strftime('%A, %B %d')}"

def search_web(query):
    """Search the web"""
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    return f"Here's what I found for {query}"

def get_weather(city):
    """Get weather information (placeholder)"""
    weather_data = {
        "sunny": "sunny with clear skies",
        "cloudy": "partly cloudy",
        "rainy": "raining with possible thunderstorms",
        "snowy": "snowing lightly"
    }
    
    conditions = list(weather_data.keys())
    condition = random.choice(conditions)
    temperature = random.randint(60, 85)
    
    return f"The weather in {city} is currently {weather_data[condition]} with a temperature of {temperature} degrees Fahrenheit."

def tell_joke():
    """Tell a joke"""
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "What do you call a bear with no teeth? A gummy bear!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "I'm reading a book about anti-gravity. It's impossible to put down!",
        "What's the best thing about Switzerland? I don't know, but the flag is a big plus!"
    ]
    return random.choice(jokes)

def get_fact():
    """Get a random fun fact"""
    facts = [
        "The shortest war in history was between Britain and Zanzibar in 1896. It lasted only 38 minutes.",
        "Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3,000 years old and still perfectly edible.",
        "Octopuses have three hearts, two stomachs, and blue blood.",
        "The human nose can detect over 1 trillion different scents.",
        "A day on Venus is longer than a year on Venus. It takes 243 Earth days to rotate once on its axis, but only 225 Earth days to orbit the Sun.",
        "The world's oldest known living tree is over 5,000 years old."
    ]
    return random.choice(facts)

def get_quote():
    """Get a motivational quote"""
    quotes = [
        "The only way to do great work is to love what you do. - Steve Jobs",
        "Success is not final, failure is not fatal: It is the courage to continue that counts. - Winston Churchill",
        "Believe you can and you're halfway there. - Theodore Roosevelt",
        "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
        "It does not matter how slowly you go as long as you do not stop. - Confucius"
    ]
    return random.choice(quotes)

def play_music():
    """Play music"""
    songs = ["Imagine by John Lennon", "Bohemian Rhapsody by Queen", "Hotel California by Eagles"]
    song = random.choice(songs)
    speak(f"Playing {song}")
    return f"Playing {song}"

def set_reminder(reminder_text, time_minutes=15):
    """Set a reminder"""
    reminder_time = datetime.datetime.now() + timedelta(minutes=time_minutes)
    speak(f"Setting reminder for {reminder_text} at {reminder_time.strftime('%H:%M')}")
    return f"Reminder set for {reminder_text} in {time_minutes} minutes"

def get_news():
    """Get latest news headlines"""
    news_headlines = [
        "Scientists discover new species of deep-sea creature in Pacific Ocean",
        "Renewable energy sources now power 30% of global electricity",
        "Breakthrough in quantum computing could revolutionize technology",
        "New study shows benefits of meditation on brain health",
        "SpaceX launches record-breaking number of satellites into orbit"
    ]
    return f"Here are some top headlines: {random.choice(news_headlines)}"

def get_tech_updates():
    """Get technology updates"""
    tech_updates = [
        "Apple announces new AI-powered features for iPhone 15 series",
        "Tesla unveils self-driving robot for home delivery services",
        "Google releases new AI model capable of complex reasoning tasks",
        "Microsoft introduces holographic interface for Windows 12",
        "NASA confirms discovery of potentially habitable exoplanet"
    ]
    return random.choice(tech_updates)

def calculate(expression):
    """Perform basic calculations"""
    try:
        result = eval(expression)
        return f"The result is {result}"
    except Exception as e:
        return f"I couldn't calculate that. Please check your expression."

def get_stock_price(symbol):
    """Get stock price (placeholder)"""
    prices = {"AAPL": 175.42, "GOOGL": 2850.33, "MSFT": 345.67}
    if symbol.upper() in prices:
        return f"The current price of {symbol.upper()} is ${prices[symbol.upper()]:.2f}"
    else:
        return f"I couldn't find information about {symbol}. Try another stock symbol."

def open_app(app_name):
    """Open applications"""
    app_names = {
        "chrome": "google chrome",
        "firefox": "mozilla firefox",
        "edge": "microsoft edge",
        "notepad": "notepad",
        "calculator": "calc.exe",
        "settings": "ms-settings:"
    }
    
    if app_name.lower() in app_names:
        try:
            os.system(f"start {app_names[app_name.lower()]}")
            return f"Opening {app_name.capitalize()}"
        except:
            return f"Couldn't open {app_name}"
    else:
        return f"I don't know how to open {app_name}"

def tell_story():
    """Tell a short story"""
    stories = [
        "Once upon a time, in a magical forest, there lived a wise old owl who knew all the secrets of nature. One day, a curious little rabbit asked the owl about the meaning of life. The owl replied, 'The meaning of life is to live it fully, with curiosity and kindness.' And from that day on, the rabbit lived each moment with wonder and joy.",
        "In a distant galaxy, a young astronaut discovered a mysterious planet with floating islands and rainbow rivers. As she explored, she found ancient ruins that held the key to interstellar travel. With her knowledge, she helped unite the galaxies in peace and harmony."
    ]
    return random.choice(stories)

def get_mood():
    """Get mood analysis"""
    moods = ["happy", "calm", "energetic", "peaceful", "focused"]
    return f"I sense you're feeling {random.choice(moods)} today."

def get_celebrity_info(name):
    """Get information about celebrities and high-profile people"""
    # Dictionary of notable people with brief information
    celebrity_info = {
        "elon musk": {
            "name": "Elon Musk",
            "title": "CEO of Tesla, SpaceX, Neuralink",
            "bio": "American entrepreneur and business magnate known for his work in electric vehicles, space exploration, and artificial intelligence.",
            "achievements": ["Founded Tesla Motors", "Founded SpaceX", "Developed Neuralink", "Pioneered sustainable energy solutions"],
            "net_worth": "$200 billion"
        },
        "bill gates": {
            "name": "Bill Gates",
            "title": "Co-founder of Microsoft",
            "bio": "American businessman, software developer, and philanthropist who co-founded Microsoft Corporation.",
            "achievements": ["Co-founded Microsoft", "Developed Windows operating system", "Philanthropy through Bill & Melinda Gates Foundation", "Global health initiatives"],
            "net_worth": "$130 billion"
        },
        "steve jobs": {
            "name": "Steve Jobs",
            "title": "Co-founder of Apple Inc.",
            "bio": "American entrepreneur and inventor who played a pivotal role in the development of personal computing and digital music.",
            "achievements": ["Co-founded Apple Computer", "Revolutionized personal computing", "Introduced iPod, iPhone, iPad", "Designed revolutionary user interfaces"],
            "net_worth": "$10 billion"
        },
        "mark zuckerberg": {
            "name": "Mark Zuckerberg",
            "title": "CEO of Meta Platforms",
            "bio": "American entrepreneur and programmer who founded Facebook, now Meta Platforms.",
            "achievements": ["Founded Facebook", "Led social media revolution", "Invested in virtual reality", "Advocated for internet access"],
            "net_worth": "$120 billion"
        },
        "jeff bezos": {
            "name": "Jeff Bezos",
            "title": "Founder of Amazon",
            "bio": "American entrepreneur and founder of Amazon, the world's largest online retailer.",
            "achievements": ["Founded Amazon", "Revolutionized e-commerce", "Founded Blue Origin", "Pioneer in space tourism"],
            "net_worth": "$180 billion"
        },
        "lady gaga": {
            "name": "Lady Gaga",
            "title": "Pop Singer and Actress",
            "bio": "American singer, songwriter, and actress known for her powerful vocals and flamboyant performances.",
            "achievements": ["Won multiple Grammy Awards", "Academy Award winner for 'Shallow'", "Advocate for LGBTQ+ rights", "Charity work"],
            "net_worth": "$320 million"
        },
        "taylor swift": {
            "name": "Taylor Swift",
            "title": "Country and Pop Singer",
            "bio": "American singer-songwriter known for her narrative songwriting and genre-spanning music.",
            "achievements": ["Multiple Grammy Awards", "Record-breaking concert tours", "Influential female artist", "Songwriting accolades"],
            "net_worth": "$1.1 billion"
        },
        "jennifer lawrence": {
            "name": "Jennifer Lawrence",
            "title": "Actress",
            "bio": "American actress known for her roles in blockbuster films and critically acclaimed performances.",
            "achievements": ["Academy Award winner", "Golden Globe winner", "Starred in Hunger Games franchise", "Advocate for gender equality"],
            "net_worth": "$125 million"
        },
        "dwayne johnson": {
            "name": "Dwayne Johnson",
            "title": "Actor and Former Professional Wrestler",
            "bio": "American actor, producer, and former professional wrestler known for his charisma and physical presence.",
            "achievements": ["WWE Champion", "Box office success", "Popular action star", "Entrepreneurial ventures"],
            "net_worth": "$300 million"
        },
        "chris hemsworth": {
            "name": "Chris Hemsworth",
            "title": "Actor",
            "bio": "Australian actor known for portraying Thor in the Marvel Cinematic Universe.",
            "achievements": ["Thor in MCU", "Popular action star", "Successful film career", "Environmental advocacy"],
            "net_worth": "$100 million"
        },
        "emma stone": {
            "name": "Emma Stone",
            "title": "Actress",
            "bio": "American actress known for her versatile performances and comedic timing.",
            "achievements": ["Academy Award winner", "Golden Globe winner", "Starred in major franchises", "Critical acclaim"],
            "net_worth": "$80 million"
        },
        "robert downey jr": {
            "name": "Robert Downey Jr.",
            "title": "Actor",
            "bio": "American actor known for his role as Iron Man in the Marvel Cinematic Universe.",
            "achievements": ["Iron Man in MCU", "Academy Award winner", "Rehabilitation success story", "Versatile acting range"],
            "net_worth": "$300 million"
        },
        "scarlett johansson": {
            "name": "Scarlett Johansson",
            "title": "Actress",
            "bio": "American actress known for her roles in superhero films and independent cinema.",
            "achievements": ["Black Widow in MCU", "Academy Award nominee", "Versatile performer", "Advocate for women's rights"],
            "net_worth": "$160 million"
        },
        "tom hanks": {
            "name": "Tom Hanks",
            "title": "Actor",
            "bio": "American actor known for his versatility and consistently excellent performances.",
            "achievements": ["Academy Award winner", "Golden Globe winner", "Iconic roles", "Humanitarian work"],
            "net_worth": "$400 million"
        },
        "angelina jolie": {
            "name": "Angelina Jolie",
            "title": "Actress and UN Goodwill Ambassador",
            "bio": "American actress, filmmaker, and humanitarian known for her activism and charitable work.",
            "achievements": ["Academy Award winner", "UN Ambassador", "Film director", "Humanitarian efforts"],
            "net_worth": "$100 million"
        },
        "kate winslet": {
            "name": "Kate Winslet",
            "title": "Actress",
            "bio": "British actress known for her emotional depth and powerful performances.",
            "achievements": ["Academy Award winner", "Golden Globe winner", "Iconic roles", "International acclaim"],
            "net_worth": "$80 million"
        },
        "george clooney": {
            "name": "George Clooney",
            "title": "Actor and Activist",
            "bio": "American actor, filmmaker, and activist known for his charm and philanthropic work.",
            "achievements": ["Academy Award winner", "Humanitarian work", "Film producer", "Political activism"],
            "net_worth": "$500 million"
        },
        "meryl streep": {
            "name": "Meryl Streep",
            "title": "Actress",
            "bio": "American actress considered one of the greatest performers of her generation.",
            "achievements": ["Record-breaking Academy Awards", "Golden Globe winner", "Versatile performer", "Cultural icon"],
            "net_worth": "$100 million"
        },
        "denzel washington": {
            "name": "Denzel Washington",
            "title": "Actor",
            "bio": "American actor known for his powerful performances and commanding presence.",
            "achievements": ["Academy Award winner", "Golden Globe winner", "Legendary status", "Director"],
            "net_worth": "$250 million"
        },
        "cristiano ronaldo": {
            "name": "Cristiano Ronaldo",
            "title": "Professional Footballer",
            "bio": "Portuguese professional footballer widely regarded as one of the greatest players of all time.",
            "achievements": ["Ballon d'Or winner", "UEFA Champions League winner", "All-time leading scorer", "Global brand ambassador"],
            "net_worth": "$500 million"
        },
        "lionel messi": {
            "name": "Lionel Messi",
            "title": "Professional Footballer",
            "bio": "Argentine professional footballer considered one of the greatest players in history.",
            "achievements": ["Ballon d'Or winner", "FIFA World Cup winner", "Record-breaking goals", "Global ambassador"],
            "net_worth": "$450 million"
        },
        "serena williams": {
            "name": "Serena Williams",
            "title": "Tennis Player",
            "bio": "American professional tennis player considered one of the greatest athletes of all time.",
            "achievements": ["23 Grand Slam titles", "Olympic gold medalist", "Fashion designer", "Activist"],
            "net_worth": "$200 million"
        },
        "nike": {
            "name": "Nike",
            "title": "Sports Brand",
            "bio": "American multinational corporation specializing in athletic footwear, apparel, and equipment.",
            "achievements": ["Global sports brand leader", "Innovative product design", "Major sponsorships", "Cultural impact"],
            "net_worth": "$150 billion"
        },
        "apple": {
            "name": "Apple Inc.",
            "title": "Technology Company",
            "bio": "American multinational technology company known for its consumer electronics and software.",
            "achievements": ["iPhone revolution", "iPad innovation", "App Store ecosystem", "Global market leader"],
            "net_worth": "$2.8 trillion"
        },
        "tesla": {
            "name": "Tesla, Inc.",
            "title": "Automotive and Energy Company",
            "bio": "American electric vehicle and clean energy company founded by Elon Musk.",
            "achievements": ["Electric vehicle pioneer", "Solar energy solutions", "Autonomous driving", "Energy storage"],
            "net_worth": "$700 billion"
        }
    }
    
    name_lower = name.lower().strip()
    
    if name_lower in celebrity_info:
        person = celebrity_info[name_lower]
        info = f"Here's information about {person['name']}:\n"
        info += f"Title: {person['title']}\n"
        info += f"Bio: {person['bio']}\n"
        info += f"Key Achievements: {', '.join(person['achievements'])}\n"
        info += f"Net Worth: {person['net_worth']}"
        
        return info
    else:
        # Try to get information from Wikipedia
        try:
            summary = wikipedia.summary(name, sentences=2)
            return f"According to Wikipedia: {summary}"
        except wikipedia.exceptions.DisambiguationError as e:
            return f"There are multiple results for {name}. Please be more specific."
        except wikipedia.exceptions.PageError:
            return f"I couldn't find information about {name} on Wikipedia."

def set_user_preference(key, value):
    """Set user preference"""
    user_preferences[key] = value
    return f"Got it! I'll remember that you like {value}."

def get_user_preference(key):
    """Get user preference"""
    if user_preferences[key]:
        return user_preferences[key]
    else:
        return None

def main():
    """Main function to run the assistant"""
    speak("Hello! I'm your advanced voice assistant. How can I help you today?")
    
    while True:
        query = listen()
        
        # Exit commands - properly handles shutdown
        if any(word in query for word in ["goodbye", "exit", "stop", "quit", "leave", "shutdown", "turn off"]):
            # Check if user wants to confirm shutdown
            if any(word in query for word in ["goodbye", "bye", "see you later", "later"]):
                speak("Goodbye! Have a wonderful day!")
                break
            elif any(word in query for word in ["exit", "quit", "stop", "shutdown", "turn off"]):
                speak("Okay, shutting down. Goodbye!")
                break
        
        # Time commands
        elif any(word in query for word in ["time", "what time"]):
            speak(get_time())
            
        # Date commands
        elif any(word in query for word in ["date", "today", "day"]):
            speak(get_date())
            
        # Day of week
        elif "day" in query or "week" in query:
            speak(f"Today is {get_day_of_week()}")
            
        # Week info
        elif "week" in query and "info" in query:
            speak(get_week_info())
            
        # Web search
        elif "search" in query or "find" in query:
            search_term = query.replace("search", "").replace("find", "").strip()
            if search_term:
                speak(search_web(search_term))
            else:
                speak("Please tell me what you want to search for.")
                
        # Weather
        elif "weather" in query:
            if "in" in query:
                city = query.split("in")[1].strip()
            else:
                city = "your location"
            speak(get_weather(city))
            
        # Jokes
        elif any(word in query for word in ["joke", "funny", "laugh"]):
            speak(tell_joke())
            
        # Facts
        elif any(word in query for word in ["fact", "interesting", "did you know"]):
            speak(get_fact())
            
        # Quotes
        elif any(word in query for word in ["quote", "inspire", "motivation"]):
            speak(get_quote())
            
        # Music
        elif any(word in query for word in ["music", "play", "song"]):
            speak(play_music())
            
        # Reminders
        elif any(word in query for word in ["remember", "remind", "set reminder"]):
            if "minutes" in query:
                time_minutes = int(query.split("minutes")[0].split(" ")[-1])
                reminder_text = query.replace(f"{time_minutes} minutes", "").strip()
                speak(set_reminder(reminder_text, time_minutes))
            else:
                reminder_text = query.replace("remember", "").strip()
                speak(set_reminder(reminder_text))
                
        # News
        elif any(word in query for word in ["news", "headlines", "latest"]):
            speak(get_news())
            
        # Tech updates
        elif any(word in query for word in ["tech", "technology", "updates"]):
            speak(get_tech_updates())
            
        # Calculations
        elif any(word in query for word in ["calculate", "math", "plus", "minus", "times", "divided"]):
            try:
                expression = query.replace("calculate", "").replace("math", "").strip()
                if expression:
                    speak(calculate(expression))
                else:
                    speak("Please provide a calculation.")
            except:
                speak("I couldn't understand the calculation. Please try again.")
                
        # Stock prices
        elif any(word in query for word in ["stock", "price", "market"]):
            if "of" in query:
                symbol = query.split("of")[1].strip()
                speak(get_stock_price(symbol))
            else:
                speak("Please specify which stock you want to know about.")
                
        # Open applications
        elif any(word in query for word in ["open", "launch", "start"]):
            app_name = query.replace("open", "").replace("launch", "").replace("start", "").strip()
            if app_name:
                speak(open_app(app_name))
            else:
                speak("Please tell me which application you want to open.")
                
        # Stories
        elif any(word in query for word in ["story", "tell me", "narrate"]):
            speak(tell_story())
            
        # Mood
        elif any(word in query for word in ["how are you", "feeling", "mood"]):
            speak(get_mood())
            
        # Wikipedia search
        elif "wikipedia" in query or "wiki" in query:
            search_term = query.replace("wikipedia", "").replace("wiki", "").strip()
            if search_term:
                try:
                    summary = wikipedia.summary(search_term, sentences=2)
                    speak(f"According to Wikipedia: {summary}")
                except wikipedia.exceptions.DisambiguationError as e:
                    speak(f"There are multiple results for {search_term}. Please be more specific.")
                except wikipedia.exceptions.PageError:
                    speak(f"I couldn't find information about {search_term} on Wikipedia.")
            else:
                speak("Please tell me what you want to search on Wikipedia.")
                
        # Celebrity information
        elif any(word in query for word in ["who is", "tell me about", "information about", "celebrity", "famous person"]):
            # Extract name from query
            if "who is" in query:
                name = query.replace("who is", "").strip()
            elif "tell me about" in query:
                name = query.replace("tell me about", "").strip()
            elif "information about" in query:
                name = query.replace("information about", "").strip()
            else:
                name = query.strip()
            
            if name:
                speak(get_celebrity_info(name))
            else:
                speak("Please tell me who you'd like to know about.")
                
        # Name recognition and personalized responses
        elif "my name is" in query or "call me" in query:
            # Extract name from query
            if "my name is" in query:
                name = query.replace("my name is", "").strip()
            elif "call me" in query:
                name = query.replace("call me", "").strip()
            
            if name:
                user_preferences['name'] = name
                speak(f"Nice to meet you, {name}! I'll remember your name.")
            else:
                speak("I couldn't hear your name. Could you please say it again?")
                
        # Personalized greetings
        elif any(word in query for word in ["hello", "hi", "hey"]):
            if user_preferences['name']:
                speak(f"Hello {user_preferences['name']}! How are you doing today?")
            else:
                speak("Hello! How can I help you today?")
                
        # Ask about user preferences
        elif "what" in query and "like" in query:
            if "color" in query:
                if user_preferences['favorite_color']:
                    speak(f"You told me your favorite color is {user_preferences['favorite_color']}.")
                else:
                    speak("I don't know your favorite color yet. What's your favorite color?")
                    
            elif "music" in query:
                if user_preferences['favorite_music']:
                    speak(f"You told me your favorite music is {user_preferences['favorite_music']}.")
                else:
                    speak("I don't know your favorite music yet. What's your favorite type of music?")
                    
            elif "food" in query:
                if user_preferences['favorite_food']:
                    speak(f"You told me your favorite food is {user_preferences['favorite_food']}.")
                else:
                    speak("I don't know your favorite food yet. What's your favorite food?")
                    
            else:
                speak("I don't know what you like yet. Would you like to tell me something about yourself?")
                
        # Set preferences
        elif "favorite" in query:
            if "color" in query:
                color = query.replace("favorite color", "").strip()
                if color:
                    set_user_preference('favorite_color', color)
                else:
                    speak("Could you please tell me your favorite color?")
                    
            elif "music" in query:
                music = query.replace("favorite music", "").strip()
                if music:
                    set_user_preference('favorite_music', music)
                else:
                    speak("Could you please tell me your favorite type of music?")
                    
            elif "food" in query:
                food = query.replace("favorite food", "").strip()
                if food:
                    set_user_preference('favorite_food', food)
                else:
                    speak("Could you please tell me your favorite food?")
                    
            else:
                speak("I can remember your favorite color, music, or food. Would you like to tell me about one?")
                
        # General questions
        elif "who are you" in query:
            speak("I'm your advanced voice assistant, powered by Python. I can help with information, entertainment, and productivity tasks.")
            
        elif "name" in query:
            if user_preferences['name']:
                speak(f"You've told me your name is {user_preferences['name']}.")
            else:
                speak("I don't know your name yet. You can tell me by saying 'My name is [Your Name]' or 'Call me [Your Name]'.")
            
        elif "help" in query:
            help_text = """
            I can help you with:
            • Telling time and date
            • Searching the web
            • Getting weather information
            • Telling jokes and fun facts
            • Playing music
            • Setting reminders
            • Getting news and tech updates
            • Performing calculations
            • Opening applications
            • Telling stories
            • Answering questions about famous people
            • Remembering your name and preferences
            • Providing personalized responses
            """
            speak("Here's what I can do:")
            print(help_text)
            
        # Default response
        else:
            responses = [
                "I'm not sure how to help with that yet. I'm still learning.",
                "That's an interesting request. Let me think about it.",
                "I don't have information about that right now.",
                "Could you please rephrase that?",
                "I'm working on becoming smarter every day!"
            ]
            speak(random.choice(responses))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        speak("Goodbye! Have a great day!")