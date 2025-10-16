import ollama

def analisar_sentimento(texto):
    resposta = ollama.chat(model="gemma3", messages=[{"role": "user", "content": texto}])
    sentimento = resposta['message']['content'].lower()  
    
    
    if "feliz" in sentimento or "gostei" in sentimento or "bom" in sentimento or "excelente" in sentimento:
        return "Sentimento: Positivo"
    elif "triste" in sentimento or "não gostei" in sentimento or "ruim" in sentimento or "péssimo" in sentimento:
        return "Sentimento: Negativo"
    else:
        return "Sentimento: Neutro"
    
while True:
    texto = str(input("Digite o texto para analise de sentimento ou 'sair' para encerrar: "))
    if texto.lower() == 'sair':
        break
        
    resultado = analisar_sentimento(texto)
    print(resultado)

