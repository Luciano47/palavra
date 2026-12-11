#!/usr/bin/env python3
"""Análise e jogo de palavra: letras, vogais, palíndromo e embaralhar.

Uso:
    python3 palavra.py              # demo com palavras de exemplo
    python3 palavra.py arara        # analisa a palavra informada
    python3 palavra.py --teste      # roda os testes internos
"""

import random
import sys
import unicodedata

VOGAIS = set("aeiou")


def normalizar(palavra):
    """Minúsculas, sem acentos e só letras (para comparar de verdade)."""
    texto = unicodedata.normalize("NFKD", palavra.lower())
    return "".join(c for c in texto if c.isalpha() and not unicodedata.combining(c))


def contar_vogais(palavra):
    return sum(1 for c in normalizar(palavra) if c in VOGAIS)


def contar_consoantes(palavra):
    return sum(1 for c in normalizar(palavra) if c not in VOGAIS)


def eh_palindromo(palavra):
    limpa = normalizar(palavra)
    return bool(limpa) and limpa == limpa[::-1]


def embaralhar(palavra, seed=47):
    """Embaralha as letras; com a mesma seed, o resultado é sempre o mesmo."""
    letras = list(palavra)
    random.Random(seed).shuffle(letras)
    return "".join(letras)


def analisar(palavra):
    limpa = normalizar(palavra)
    print(f"Palavra: {palavra}")
    print(f"   letras: {len(limpa)} | vogais: {contar_vogais(palavra)} "
          f"| consoantes: {contar_consoantes(palavra)}")
    print(f"   palíndromo: {'sim ✅' if eh_palindromo(palavra) else 'não'}")
    print(f"   embaralhada (jogo): {embaralhar(palavra)}")


def testar():
    assert normalizar("Segurança") == "seguranca"
    assert contar_vogais("seguranca") == 4
    assert contar_consoantes("seguranca") == 5
    assert eh_palindromo("arara") and eh_palindromo("Radar") and eh_palindromo("ovo")
    assert not eh_palindromo("python") and not eh_palindromo("")
    embaralhada = embaralhar("python")
    assert sorted(embaralhada) == sorted("python"), "embaralhar não perde letras"
    assert embaralhar("python", seed=47) == embaralhada, "mesma seed, mesmo resultado"
    print("OK - palavra.py: todos os testes passaram")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--teste"]
    if "--teste" in sys.argv:
        testar()
    elif args:
        analisar(args[0])
    else:
        for exemplo in ("segurança", "arara", "python", "radar"):
            analisar(exemplo)
            print()
