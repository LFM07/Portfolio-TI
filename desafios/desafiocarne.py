temperatura = int(input("Digite a temperatura da carne(em celsius): "))

if temperatura >= 48 or temperatura <= 53: 
    print(f"Temperatura {temperatura} esta Selada")
elif temperatura >= 54 or temperatura <= 59:
    print(f"Temperatura {temperatura} esta Ao ponto para mal passada")
elif temperatura >= 60 or temperatura <= 64:
    print(f"Temperatura {temperatura} esta Ao ponto")
elif temperatura >= 65 or temperatura <= 70:
    print(f"Temperatura {temperatura} esta Ao ponto para bem passada")
elif temperatura >=  71 or temperatura <= 77:
    print(f"Temperatura {temperatura} esta bem passada")
elif temperatura > 78:
    print("A carne esta queimada")
else:
    print("Cozinhar por  mais alguns minutos")
