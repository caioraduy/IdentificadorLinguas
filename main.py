import requests
import re
import unicodedata
from bs4 import BeautifulSoup

class String:
    def __init__(self, url):
        self.url= url
        self.texto = None
        self.perfis = None
        self.frequencias = None

    def baixar_texto(self):
        headers = {"User-Agent": "MeuTrabalhoFaculdade/1.0 (contato@exemplo.com)"}
        response = requests.get(self.url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        self.texto = soup.get_text(separator=" ", strip=True)
        print("Texto baixado:", self.texto[:300])  # imprime só os 300 primeiros chars pra não poluir

    def limpar_texto(self):
        self.texto = self.texto.lower()
        self.texto = unicodedata.normalize("NFD", self.texto)
        self.texto = "".join(c for c in self.texto if unicodedata.category(c) != "Mn")
        self.texto = re.sub(r"[^a-z]", "", self.texto)
        print("Texto limpo:", self.texto)

    def calcular_frequencia(self):
        lista_letras= ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k","l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
        frequencias = {}
        for i in range(0, len(lista_letras)):
            letra = lista_letras[i]
            frequencia = 0
            for j in range(0, len(self.texto)):
                if letra == self.texto[j]:
                    frequencia = frequencia + 1
            frequencias[letra] = (frequencia / len(self.texto)) * 100
            print(f'A letra {letra} teve frequencia: {frequencias[letra]}')
        self.frequencias = frequencias



    def carrega_perfis(self):
        self.perfis ={
            "portugues": {
                "a": 14.63, "b": 1.04, "c": 3.88, "d": 4.99, "e": 12.57,
                "f": 1.02, "g": 1.30, "h": 1.28, "i": 6.18, "j": 0.40,
                "k": 0.02, "l": 2.78, "m": 4.74, "n": 5.05, "o": 10.73,
                "p": 2.52, "q": 1.20, "r": 6.53, "s": 7.81, "t": 4.34,
                "u": 4.63, "v": 1.67, "w": 0.01, "x": 0.21, "y": 0.01,
                "z": 0.47,
            },
            "ingles": {
                "a": 8.17, "b": 1.49, "c": 2.78, "d": 4.25, "e": 12.70,
                "f": 2.23, "g": 2.02, "h": 6.09, "i": 6.97, "j": 0.15,
                "k": 0.77, "l": 4.03, "m": 2.41, "n": 6.75, "o": 7.51,
                "p": 1.93, "q": 0.10, "r": 5.99, "s": 6.33, "t": 9.06,
                "u": 2.76, "v": 0.98, "w": 2.36, "x": 0.15, "y": 1.97,
                "z": 0.07,
            },
            "espanhol": {
                "a": 12.53, "b": 1.42, "c": 4.68, "d": 5.86, "e": 13.68,
                "f": 0.69, "g": 1.01, "h": 0.70, "i": 6.25, "j": 0.44,
                "k": 0.02, "l": 4.97, "m": 3.15, "n": 7.01, "o": 8.68,
                "p": 2.51, "q": 0.88, "r": 6.87, "s": 7.98, "t": 4.63,
                "u": 3.93, "v": 0.90, "w": 0.02, "x": 0.22, "y": 0.90,
                "z": 0.52,
            },
        }

    def comparar_texto(self):
        distancias = {}
        for idioma in self.perfis:
            distancia = 0
            for letra in self.perfis[idioma]:
                distancia = distancia + abs(self.frequencias[letra] - self.perfis[idioma][letra])
            distancias[idioma] = distancia
        print(min(distancias, key=distancias.get))
        return min(distancias, key=distancias.get)



if __name__ == "__main__":
    s = String("https://www.apple.com/")
    s.baixar_texto()
    s.limpar_texto()
    s.calcular_frequencia()
    s.carrega_perfis()
    s.comparar_texto()


