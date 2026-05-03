import math
import requests
import re
import unicodedata
from bs4 import BeautifulSoup


# Classe que representa um "texto" baixado de uma URL e que sera analisado
# para identificar em qual idioma ele esta escrito.
class String:
    def __init__(self, url):
        # URL informada pelo usuario (pagina que sera analisada).
        self.url= url
        # Texto extraido da pagina (sera preenchido por baixar_texto()).
        self.texto = None
        # Perfis de frequencia de letras de cada idioma (preenchido por carrega_perfis()).
        self.perfis = None
        # Frequencia das letras no texto baixado (preenchido por calcular_frequencia()).
        self.frequencias = None

    def baixar_texto(self):
        # Define um User-Agent para o servidor saber quem esta acessando
        # (algumas paginas bloqueiam acessos sem essa informacao).
        headers = {"User-Agent": "MeuTrabalhoFaculdade/1.0 (contato@exemplo.com)"}
        # Faz a requisicao HTTP GET para baixar o HTML da pagina.
        response = requests.get(self.url, headers=headers)
        # Usa o BeautifulSoup para interpretar o HTML retornado.
        soup = BeautifulSoup(response.text, "html.parser")
        # Extrai apenas o texto visivel da pagina (sem as tags HTML).
        # separator=" " coloca um espaco entre os blocos de texto.
        # strip=True remove espacos em branco do inicio e fim.
        self.texto = soup.get_text(separator=" ", strip=True)
        print("Texto baixado:", self.texto[:300])  # imprime só os 300 primeiros chars pra não poluir

    def limpar_texto(self):
        # Converte tudo para minusculas para padronizar.
        self.texto = self.texto.lower()
        # Normaliza usando NFD: separa as letras dos seus acentos.
        # Ex.: "á" vira "a" + "´" (dois caracteres unicode separados).
        self.texto = unicodedata.normalize("NFD", self.texto)
        # Remove os acentos: apaga todos os caracteres da categoria "Mn"
        # (Mark, Nonspacing - que sao justamente os sinais de acentuacao).
        self.texto = "".join(c for c in self.texto if unicodedata.category(c) != "Mn")
        # Remove tudo que nao for letra de a a z (numeros, pontuacao, espacos, etc.).
        self.texto = re.sub(r"[^a-z]", "", self.texto)
        print("Texto limpo:", self.texto)

    def calcular_frequencia(self):
        # Lista com todas as letras do alfabeto que serao analisadas.
        lista_letras= ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k","l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
        # Dicionario que vai armazenar o percentual de cada letra.
        frequencias = {}
        # Para cada letra do alfabeto...
        for i in range(0, len(lista_letras)):
            letra = lista_letras[i]
            # Conta quantas vezes essa letra aparece no texto.
            frequencia = 0
            for j in range(0, len(self.texto)):
                if letra == self.texto[j]:
                    frequencia = frequencia + 1
            # Calcula a frequencia em porcentagem (quantas vezes / total * 100).
            frequencias[letra] = (frequencia / len(self.texto)) * 100
            print(f'A letra {letra} teve frequencia: {frequencias[letra]}')
        # Salva o dicionario de frequencias no atributo da classe.
        self.frequencias = frequencias



    def carrega_perfis(self):
        # Dicionario com os perfis de referencia para cada idioma.
        # Cada idioma tem um sub-dicionario com a frequencia esperada (em %)
        # de cada letra naquela lingua, baseado em estudos linguisticos.
        # Esses valores serao comparados com as frequencias do texto baixado.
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
        # Dicionario que vai guardar a "distancia" do texto para cada idioma.
        # Quanto menor a distancia, mais parecido o texto eh com o perfil daquele idioma.
        distancias = {}
        # Para cada idioma carregado...
        for idioma in self.perfis:
            soma_quadrados = 0
            # Soma o quadrado da diferenca entre a frequencia da letra no texto
            # e a frequencia esperada da letra no idioma.
            for letra in self.perfis[idioma]:
                diferenca = self.frequencias[letra] - self.perfis[idioma][letra]
                soma_quadrados = soma_quadrados + diferenca ** 2
            # Distancia euclidiana = raiz quadrada da soma dos quadrados das diferencas.
            distancias[idioma] = math.sqrt(soma_quadrados)
        # Encontra o idioma com a MENOR distancia (mais proximo do perfil do texto)
        # e imprime/retorna esse idioma como resposta final.
        print(min(distancias, key=distancias.get))
        return min(distancias, key=distancias.get)