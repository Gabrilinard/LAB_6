import re
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from tarefa1.frequencias import contar_pares, meu_vocabulario

def unir_pares(par, vocab_antigo):
    vocab_novo = {}
    parte1 = re.escape(par[0])
    parte2 = re.escape(par[1])

    padrao = re.compile(r'(?<![^\s])' + parte1 + r' ' + parte2 + r'(?![^\s])')
    combinacao = par[0] + par[1]

    for palavra in vocab_antigo:
        palavra_atualizada = padrao.sub(combinacao, palavra)
        vocab_novo[palavra_atualizada] = vocab_antigo[palavra]

    return vocab_novo

def treinar_bpe(vocab_inicial, k_fusões=5):
    print(f"TAREFA 2 — Loop de Fusão BPE (K = {k_fusões})")

    vocab_atual = dict(vocab_inicial)

    for i in range(1, k_fusões + 1):
        estatisticas = contar_pares(vocab_atual)
        
        if not estatisticas:
            print(f"\nRodada {i}: Acabaram os pares. Parando...")
            break

        melhor_par = max(estatisticas, key=lambda p: (estatisticas[p], p))
        frequencia_par = estatisticas[melhor_par]

        vocab_atual = unir_pares(melhor_par, vocab_atual)

        print(f"\nRodada {i}")
        print(f"  Par escolhido: {melhor_par} (visto {frequencia_par} vezes)")
        print("  Como ficou o vocabulário:")
        for p, f in vocab_atual.items():
            print(f"    '{p}': {f}")

    print("\nVALIDAÇÃO: Checando os tokens finais")
    todos_tokens = set()
    for p in vocab_atual:
        todos_tokens.update(p.split())

    alvo = 'est</w>'
    achou_sufixo = alvo in todos_tokens
    
    print(f"Token '{alvo}' está na lista: {achou_sufixo}")
    assert achou_sufixo, f"ERRO: Não achei o token '{alvo}'!"
    print(f"Sucesso: O sufixo '{alvo}' foi formado corretamente.")

    return vocab_atual

if __name__ == "__main__":
    resultado = treinar_bpe(meu_vocabulario, k_fusões=5)

    print("\nResultado final do vocabulário:")
    for item, qtd in resultado.items():
        print(f"  '{item}': {qtd}")