import datetime

name=input("Enter Your Name:")
hours=datetime.datetime.now().hour
if 5 <= hours <= 12:
    print("Good Morning ", name)
elif 12 <= hours <= 17:          
    print("Good Afternoon ", name)
elif 17 <= hours <= 20:             
    print("Good Evening ", name)
else:
    print("Good Night ", name)

print("Welcome To Personal Chahtbot assistant")
print("You Can Ask Me Basic Question.Type \"Bye\" To Exit The Conversation ")
responses={
    "hello": "How are You",
    "how are you": "I'm fine, What's up?",           
    "who are you": "I am basic chatbot assistant",   
    "motivate me": "Keep Learning.Every Bug in Your code Leads You To Learn More.",
    "i am happy": "Glad To Hear That.",
    "i am sad": "ohh hoo What happens?",
    "what is function": "Watch Python Playlist available on YT."
}

def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:              
            return responses[eachKey]
    return "I do not understand this.I am learning Yet."


exit_words = ["bye", "exit", "quit", "goodbye"]

while True:
    userinput = input("Ask me anything: ").strip()
    if not userinput:  
        continue

    if any(word in userinput.lower() for word in exit_words):
        print("Chatbot: Goodbye! Have a great day! 👋")
        break
    reply = getResponseOfBot(userinput)
    print("Chatbot:", reply)