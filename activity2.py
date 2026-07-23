import colorama
from colorama import Fore, Style
from textblob import Textblob

colorama.init()

print (f"{Fore.CYAN} welcome to sentient spy!{Style.RESET_ALL}")
user_name=input(f"{Fore.MAGENTA}please enter your name: {Style.RESET_ALL}").strip()
if not user_name:
    user_name="mystery agent"

conversation_history=[]

print(f"\n{Fore.CYAN}hello, agent {user_name}!")
print(f"type a sentence and, using textblob, i will analyze the sentiment in your sentence and show you")
print(f"type{Fore.YELLOW}reset{Fore.CYAN}, {Fore.YELLOW}history{Fore.CYAN}, "
      f"or{Fore.YELLOW}exit{Fore.CYAN} to quit.{Style.RESET_ALL}\n")

while True:
    user_input=input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()

    if not user_input:
        print(f"{Fore.RED}please enter some text or a valid command.{Style.RESET_ALL}")
        continue

    elif user_input.lower()=="reset":
        conversation_history.clear()
        print(f"{Fore.CYAN}all conversation history is cleared{Style.RESET_ALL}")
        continue

    elif user_input.lower()=="history":
        if not conversation_history:
            print(f"{Fore.CYAN}no conversation history yet.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}conversation history:{Style.RESET_ALL}")
            for idx, (text, polarity, sentiment_type) in enumerate(conversation_history, 
start=1):
                if sentiment_type == "Positive":

                    color = Fore.GREEN
                    emoji = "😊"

                elif sentiment_type == "Negative":
                    color = Fore.RED
                    emoji = "😞"
                else:
                    color = Fore.YELLOW
                    emoji = "😭"
                print(f"{idx}. {color}{emoji} {text} "f"Polarity: {polarity:.2f}, {sentiment_type}{Style.RESET_ALL}")
        continue
    polarity = TextBlob(user_input).sentiment.polarity
    if polarity > 0.25:
        sentiment_type = "Positive"
        color = Fore.GREEN
        emoji = "😊"
    elif polarity < -0.25:
        sentiment_type = "Negative"
        color = Fore.RED
        emoji = "😞"
    else:
        sentiment_type = "Neutral"
        color = Fore.YELLOW
        emoji = "😭"
    
    conversation_history.append((user_input, polarity, sentiment_type))
    print(f"{color}{emoji} {sentiment_type} sentiment detected! "
f"Polarity: {polarity:.2f}")
