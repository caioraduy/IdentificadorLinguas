from String import String

if __name__ == "__main__":
    # Pede ao usuario a URL da pagina que sera analisada.
    caminho = input("Digite o caminho para a página que deseja verificar a língua:")
    # Cria o objeto da classe String passando a URL.
    s = String(caminho)
    # Executa o pipeline completo na ordem: baixar -> limpar -> contar
    # -> carregar perfis -> comparar e imprimir o idioma identificado.
    s.baixar_texto()
    s.limpar_texto()
    s.calcular_frequencia()
    s.carrega_perfis()
    s.comparar_texto()