from dotenv import load_dotenv # para importar variavel local
import os # para importar variavel local
from langchain_core.messages import SystemMessage, HumanMessage
#SysteMessage: Mensagens que a IA vai responder para o usuario
#HumanMessage: Mensagens que o usuario perguntar para a IA
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
chave_api = os.getenv("OLLAMA_API_KEY") #chave API

mensagem = [
    SystemMessage(content = "Faça uma pergunta:"),
    HumanMessage(content = "Como montar o cabeçote")
]

modelo = ChatOllama(model="ollama run llama3.1")

resposta = modelo.invoke(mensagem)

print(resposta)


