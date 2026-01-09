import telebot
from dotenv import load_dotenv
import os


load_dotenv()
API_KEY = os.getenv("API_KEY")

bot = telebot.TeleBot(API_KEY)

def enviar_menu(chat_id):
    texto = """
Oiii minha vida!  
Preparei uma coisa especial pra ocê.. ❤️

Escolhe com carinho:

/menu1  -  💌 Por que eu te amo  
/menu2  -  ✨ O que eu mais gosto em você  
/menu3  -  🎁 Sua surpresa final
"""
    texto2 = "prometo que vale a pena!"
    bot.send_message(chat_id, texto)
    bot.send_message(chat_id, texto2)


@bot.message_handler(func=lambda m: m.text and m.text.lower() == "meu amor")
def iniciar(mensagem):
    enviar_menu(mensagem.chat.id)

@bot.message_handler(func=lambda m: m.text and m.text.lower() == "menu")
def voltar_menu(mensagem):
    enviar_menu(mensagem.chat.id)

@bot.message_handler(commands=["menu1"])
def opcao1(mensagem):
    texto = """
Te amo porque com vc as coisas são leves minha princesa...
             
Nesses quase 7 meses, vc me mostrou o que é parceria, o que é presença e o que é cuidado..

Eu admiro muito a mulher corajosa e focada que você é vida, meu maior presente de 2025 foi ter te conhecido.

Cê é a pessoa com quem eu quero dividir a minha vida, meu tempo e todo o meu amor ✨

(se quiser voltar, digita menu 💕)
"""

    bot.send_photo(
        mensagem.chat.id,
        photo=open("img/menu1.jpeg", "rb"),
        caption=texto
    )

@bot.message_handler(commands=["menu2"])
def opcao2(mensagem):
    texto = """
O que eu acho mais bonito não é só esse sorrisão gostoso, mas a forma como você pensa, sente e cuida de tudo que te rodeia.

Você é uma mulher incrivel, engraçada e muito querida por todo mundo que te conhece.

Obrigado por ser essa pessoa tão especial e por estar comigo em cada momento. Quero construir as coisas mais lindas do seu lado.

(se quiser voltar, digita menu 💕)
"""

    bot.send_photo(
        mensagem.chat.id,
        photo=open("img/menu2.jpeg", "rb"),
        caption=texto
    )


@bot.message_handler(commands=["menu3"])
def opcao3(mensagem):
    texto = """
Minha princesa, feliz quase 7 meses atrasado.. Peço desculpas por as vezes sumir, mas preciso que você lembre sempre que eu to focada estudando tentando conseguir um bom futuro pra gente 

Esse tempo do seu lado me mostrou que amor não precisa ser exagerado, ele precisa ser apenas simples, espontaneo e real. E o nosso é exatamente assim..

Obrigado por ter sido tão leal e presente desde o início...

Eu te amo hoje, amanhã e em tudo que ainda vamos construir juntas. Você é, e sempre vai ser, a minha escolha diária ❤️

"""

    bot.send_photo(
        mensagem.chat.id,
        photo=open("img/menu3.jpeg", "rb"),
        caption=texto
    )


@bot.message_handler(func=lambda m: True)
def mensagem_padrao(mensagem):
    bot.send_message(
        mensagem.chat.id,
        "Oi meu amor 💖\n\n"
        "Pra começar, digita: Meu amor\n"
    )

print("💖 Bot romântico iniciado...")
bot.polling()
