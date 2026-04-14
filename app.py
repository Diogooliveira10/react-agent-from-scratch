import openai
import re
import httpx
import os
from dotenv import load_dotenv

_ = load_dotenv()
from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Bom dia, como vai?"}],
    temperature=0
)

print(response.choices[0].message.content)

class Agent:
    def __init__(self, system=""):
        self.system = system
        self.messages = []
        if self.system:
            self.messages.append({"role": "system", "content": system})

    def __call__(self, message):
        self.messages.append({"role": "user", "content": message})
        result = self.execute()
        self.messages.append({"role": "assistant", "content": result})
        return result

    def execute(self):
        completion = client.chat.completions.create(
                        model="gpt-4o-mini", 
                        temperature=0,
                        messages=self.messages)
        return completion.choices[0].message.content
    
prompt = """
Você executa em um ciclo de Pensamento, Ação, PAUSA, Observação.
No final do ciclo você fornece uma Resposta
Use Pensamento para descrever seus pensamentos sobre a pergunta que foi feita.
Use Ação para executar uma das ações disponíveis - então retorne PAUSA.
Observação será o resultado da execução dessas ações.

Suas ações disponíveis são:

calcular:
ex: calcular: 4 * 7 / 3
Executa um cálculo e retorna o número - usa Python então certifique-se de usar sintaxe de ponto flutuante se necessário

preco_prato:
ex: preco_prato: Feijoada
retorna o preço do prato quando fornecido o nome

Exemplo de sessão:

Pergunta: Quanto custa uma Moqueca?
Pensamento: Devo verificar o preço da Moqueca usando preco_prato
Ação: preco_prato: Moqueca
PAUSA

Você será chamado novamente com isto:

Observação: Uma Moqueca custa R$ 89,90

Você então fornece:

Resposta: Uma Moqueca custa R$ 89,90
""".strip()

def calculate(formula):
    return eval(formula)

def preco_prato(nome):
    if nome == "Feijoada":
        return "Uma Feijoada custa R$ 75,90"
    elif nome == "Moqueca":
        return "Uma Moqueca custa R$ 89,90"
    elif nome == "Picanha":
        return "Uma Picanha custa R$ 129,90"
    else:
        return "Prato não encontrado no cardápio"

def calcular_idade(ano_nascimento):
    ano_atual = 2026
    idade = ano_atual - int(ano_nascimento)
    return f"Uma pessoa que nasceu em {ano_nascimento} tem {idade} anos em 2026"

def converter_moeda(valor_usd):
    taxa = 5.00
    valor_brl = float(valor_usd) * taxa
    return f"{valor_usd} USD = R$ {valor_brl:.2f} BRL"

known_actions = {
    "calcular": calculate,
    "calculate": calculate,
    "preco_prato": preco_prato,
    "calcular_idade": calcular_idade,
    "converter_moeda": converter_moeda
}

campeao = Agent(prompt)

result = campeao("Quanto custa uma Moqueca?")
print(result)

result = preco_prato("Moqueca")
print(result)

next_prompt = "Observation: {}".format(result)

campeao(next_prompt)

campeao.messages

action_re = re.compile(r'^Ação: (\w+): (.*)$')

def query(question, max_turns=5):
    i = 0
    bot = Agent(prompt)
    next_prompt = question
    while i < max_turns:
        i += 1
        result = bot(next_prompt)
        print(result)
        actions = [
            action_re.match(a) 
            for a in result.split('\n') 
            if action_re.match(a)
        ]
        print(actions)
        if actions:
            # Há uma ação para executar
            action, action_input = actions[0].groups()
            if action not in known_actions:
                raise Exception("Ação desconhecida: {}: {}".format(action, action_input))
            print(" -- executando {} {}".format(action, action_input))
            observation = known_actions[action](action_input)
            print("Observação:", observation)
            next_prompt = "Observação: {}".format(observation)
        else:
            return
        
question = """Tenho 2 pratos, um Feijoada e uma Picanha. \
Qual é o custo total dos dois pratos?"""
query(question)

print("\n" + "="*60)
print("TESTE 2 - Calculando idade")
print("="*60 + "\n")

question2 = "Quantos anos tem alguém que nasceu em 1995?"
query(question2)

print("\n" + "="*60)
print("TESTE 3 - Convertendo moedas")
print("="*60 + "\n")

question3 = "Quanto é 10 dólares em reais, considerando que 1 USD = 5,00 BRL?"
query(question3)