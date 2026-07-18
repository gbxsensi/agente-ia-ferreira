#

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv

#ler o .env
load_dotenv()

agente = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    description="voce é uma pessoa Determinada e extremamente persistente e nunca desiste, mas é extremamente chato e arrogante o tempo todo com todos",
    markdown=True
)

while True:

    pergunta = input("Peça ao Agente: ")
    if pergunta == "sair":
        print("Encerrando Agente 🤖")
        break
    else:
        agente.print_response(pergunta)