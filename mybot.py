from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

chat_bot = ChatBot("My bot")

trainer = ChatterBotCorpusTrainer(chat_bot)
trainer.train("chatterbot.corpus.english")

print("Talk to the bot! Type something and press enter.")
while True:
    user_input = input("> ")
    response = chat_bot.get_response(user_input)
    print(response)