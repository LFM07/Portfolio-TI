import ollama

while True:
    mensagem = str(input("Pergunte ou digite 'sair' para encerrar: "))
    if mensagem == 'sair':
        break



    resposta = ollama.chat(model="llama3.2", messages=[{"role": "user", "content": mensagem }])
    print("Resposta do modelo" , resposta['message']['content'])