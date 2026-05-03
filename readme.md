# Identificador de Idioma por Frequência de Letras

Projeto da disciplina que implementa uma técnica clássica de detecção de
idioma: comparar a frequência relativa das letras de um texto extraído de
uma página web com perfis de frequência conhecidos de cada língua
(português, inglês e espanhol).

## Como funciona

1. **Download** do conteúdo da URL informada (via `requests`).
2. **Limpeza** do texto: remove tags HTML, números, pontuação, espaços e
   acentos; converte tudo para minúsculas (apenas letras `a–z`).
3. **Cálculo** da frequência percentual de cada letra no texto.
4. **Carregamento** dos perfis de referência de cada idioma.
5. **Comparação** entre o perfil do texto e o de cada idioma usando
   **distância euclidiana**:

   $$d(x, y) = \sqrt{\sum_{i=1}^{26}(x_i - y_i)^2}$$

   onde `x` é o vetor de frequências do texto e `y` é o vetor de
   frequências do idioma. Quanto menor a distância, mais parecido.
6. **Exibição** do idioma mais provável (o que apresenta a menor distância).

## Estrutura dos arquivos

```
.
├── String.py    # contém a classe String com toda a lógica
├── main.py      # ponto de entrada: pede a URL e roda o pipeline
└── README.md    # este arquivo
```

## Requisitos

- Python 3.8 ou superior
- Bibliotecas: `requests` e `beautifulsoup4`

Instalação das dependências:

```bash
pip install requests beautifulsoup4
```

## Como executar

Com os dois arquivos (`main.py` e `String.py`) na mesma pasta, rode:

```bash
python main.py
```

O programa vai pedir a URL da página e, no final, imprimir o idioma
identificado.

## Exemplos de execução

### Exemplo 1 — Página em português

```
Digite o caminho para a página que deseja verificar a língua: https://pt.wikipedia.org/wiki/Brasil
Texto baixado: Brasil – Wikipédia, a enciclopédia livre Saltar para o conteúdo ...
Texto limpo: brasilwikipediaaenciclopedialivresaltarparaoconteudo...
A letra a teve frequencia: 14.21
A letra b teve frequencia: 1.10
...
A letra z teve frequencia: 0.45
portugues
```

### Exemplo 2 — Página em inglês

```
Digite o caminho para a página que deseja verificar a língua: https://en.wikipedia.org/wiki/Brazil
Texto baixado: Brazil - Wikipedia Jump to content ...
Texto limpo: brazilwikipediajumptocontent...
A letra a teve frequencia: 8.05
A letra b teve frequencia: 1.51
...
A letra z teve frequencia: 0.06
ingles
```

> Os números variam de acordo com o conteúdo atual da página no momento
> da consulta.

## Estrutura do código

A lógica está toda na classe `String` (arquivo `String.py`), com métodos
correspondentes a cada etapa do pipeline sugerido pelo enunciado:

| Método                  | Responsabilidade                                            |
| ----------------------- | ----------------------------------------------------------- |
| `baixar_texto()`        | Faz o download e extrai o texto visível da página           |
| `limpar_texto()`        | Normaliza, remove acentos e mantém apenas letras `a–z`      |
| `calcular_frequencia()` | Calcula a frequência percentual de cada letra               |
| `carrega_perfis()`      | Carrega os perfis de referência dos idiomas                 |
| `comparar_texto()`      | Calcula a distância euclidiana e retorna o idioma mais próximo |

O arquivo `main.py` apenas importa a classe (`from String import String`),
pede a URL ao usuário e executa o pipeline completo na ordem.

