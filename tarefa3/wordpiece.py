try:
    from transformers import AutoTokenizer
except ImportError:
    raise ImportError(
        "Putz, a biblioteca 'transformers' não tá instalada.\n"
        "Roda aí: pip install transformers"
    )

minha_frase = (
    "Os hiper-parâmetros do transformer são "
    "inconstitucionalmente difíceis de ajustar."
)

def preparar_tokenizador(modelo="bert-base-multilingual-cased"):
    print(f"Baixando/Carregando o modelo: '{modelo}'...")
    tk = AutoTokenizer.from_pretrained(modelo)
    print(f"Pronto! O vocabulário tem {tk.vocab_size:,} tokens.\n")
    return tk

def rodar_teste_tokenizacao(tokenizador, texto):
    lista_tokens = tokenizador.tokenize(texto)

    print("TAREFA 3 — Testando o WordPiece do BERT")
    print(f"\nTexto de entrada:\n  \"{texto}\"\n")
    print(f"O modelo gerou {len(lista_tokens)} tokens no total:")

    for i, item in enumerate(lista_tokens, start=1):
        detalhe = "  <-- parte interna da palavra" if item.startswith("##") else ""
        print(f"  {i:02d}: {item!r}{detalhe}")

    so_pedacos = [t for t in lista_tokens if t.startswith("##")]
    print(f"\nSub-palavras detectadas (com '##'): {len(so_pedacos)}")
    for p in so_pedacos:
        print(f"  {p!r}")

    return lista_tokens

if __name__ == "__main__":
    meu_tk = preparar_tokenizador()
    resultado = rodar_teste_tokenizacao(meu_tk, minha_frase)