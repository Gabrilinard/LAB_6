import sys

def mostrar_cabecalho(texto):
    print("\n" + "-" * 50)
    print(f"  {texto}")
    print("-" * 50)

def rodar_parte1():
    mostrar_cabecalho("PARTE 1: Contagem de Frequências")
    from tarefa1.frequencias import contar_pares, meu_vocabulario

    stats_pares = contar_pares(meu_vocabulario)

    print("Estado inicial das palavras:")
    for p, f in meu_vocabulario.items():
        print(f"  {p}: {f}")

    print("\nOs 5 pares que mais aparecem:")
    top_pares = sorted(stats_pares.items(), key=lambda item: item[1], reverse=True)[:5]
    for par, total in top_pares:
        print(f"  {par}: {total}")

    assert stats_pares[('e', 's')] == 9
    print("\nCheck de segurança: par ('e', 's') deu 9 certinho.")

def rodar_parte2():
    mostrar_cabecalho("PARTE 2: Treinamento do BPE")
    from tarefa1.frequencias import meu_vocabulario
    from tarefa2.fusao import treinar_bpe

    treinar_bpe(meu_vocabulario, k_fusões=5)

def rodar_parte3():
    mostrar_cabecalho("PARTE 3: Tokenizador do BERT")
    from tarefa3.wordpiece import preparar_tokenizador, rodar_teste_tokenizacao, minha_frase

    meu_tk = preparar_tokenizador()
    rodar_teste_tokenizacao(meu_tk, minha_frase)

if __name__ == "__main__":
    pular_bert = "--sem-bert" in sys.argv

    print("\n" + "*" * 50)
    print("  Laboratório de NLP - ICEV")
    print("  Tokenização: BPE e WordPiece")
    print("*" * 50)

    rodar_parte1()
    rodar_parte2()

    if pular_bert:
        print("\n[Aviso] Pulando a parte do BERT porque você pediu.")
    else:
        try:
            rodar_parte3()
        except ImportError:
            print("\n[Erro] Não consegui rodar a Parte 3.")
            print("  Falta instalar o 'transformers'. Tenta: pip install transformers")

    print("\n" + "*" * 50)
    print("  Fim da execução. Tudo certo!")
    print("*" * 50 + "\n")