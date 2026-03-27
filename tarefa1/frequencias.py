from collections import defaultdict

meu_vocabulario = {
    'l o w </w>': 5,
    'l o w e r </w>': 2,
    'n e w e s t </w>': 6,
    'w i d e s t </w>': 3
}

def contar_pares(dicionario_palavras):
    contagem_pares = defaultdict(int)

    for palavra, frequencia in dicionario_palavras.items():
        caracteres = palavra.split()
        for i in range(len(caracteres) - 1):
            par = (caracteres[i], caracteres[i + 1])
            contagem_pares[par] += frequencia

    return dict(contagem_pares)

if __name__ == "__main__":
    print("TAREFA 1 — Motor de Frequências BPE")

    print("\nVocabulário atual:")
    for item, freq in meu_vocabulario.items():
        print(f"  '{item}': {freq}")

    resultado_estatisticas = contar_pares(meu_vocabulario)

    print("\nFrequência encontrada para cada par:")
    pares_ordenados = sorted(resultado_estatisticas.items(), key=lambda item: item[1], reverse=True)
    
    for par, total in pares_ordenados:
        print(f"  {par}: {total}")

    total_es = resultado_estatisticas.get(('e', 's'), 0)
    
    print("\n" + "="*30)
    print(f"  VALIDAÇÃO: par ('e', 's') = {total_es}")
    
    assert total_es == 9, f"ERRO: esperado 9, obtido {total_es}"
    
    print("  O par ('e', 's') retornou 9!")
    print("  Calculado: 6x de 'newest' + 3x de 'widest'")
    print("="*30)