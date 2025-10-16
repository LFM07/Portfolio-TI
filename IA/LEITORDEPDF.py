import ollama
import pdfplumber
import os

def ler_pdf(nome_arquivo):
    """Lê o texto de um arquivo PDF que está na mesma pasta do script."""
    caminho = os.path.join(os.getcwd(), nome_arquivo)  # Obtém o caminho completo
    
    try:
        with pdfplumber.open(caminho) as pdf:
            texto = "\n".join([pagina.extract_text() for pagina in pdf.pages if pagina.extract_text()])
        return texto
    except Exception as e:
        print("❌ Erro ao ler o PDF:", e)
        return None

def chatbot_pdf(texto_pdf):
    """Inicia um chatbot que responde perguntas com base no texto do PDF."""
    print("\n📖 Chatbot iniciado! Pergunte algo sobre o documento ou digite 'sair' para encerrar.")
    
    while True:
        pergunta = input("\nVocê: ")
        if pergunta.lower() == "sair":
            print("Encerrando chatbot...")
            break
        
        resposta = ollama.chat(model="llama3.2", messages=[
            {"role": "system", "content": "Você é um assistente especializado em responder perguntas sobre um documento."},
            {"role": "user", "content": f"Baseado neste texto: {texto_pdf}\n\nPergunta: {pergunta}"}
        ])
        
        print("\n🤖 IA:", resposta["message"]["content"])

# 🟢 Início do Programa
nome_arquivo = input("Digite o nome do arquivo PDF (que está na mesma pasta do script): ")
texto_pdf = ler_pdf(nome_arquivo)

if texto_pdf:
    chatbot_pdf(texto_pdf)
else:
    print("❌ Não foi possível ler o PDF. Verifique se o arquivo está na mesma pasta do script.")
