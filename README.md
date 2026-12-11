# Palavra 🔤

Análise e jogo de palavra em Python (só biblioteca padrão): conta letras, vogais e consoantes, descobre se a palavra é palíndromo (lê igual de trás pra frente, como "arara" e "radar") e embaralha as letras para o jogo de adivinhar.

## Como rodar

```bash
python3 palavra.py              # demonstração com palavras de exemplo
python3 palavra.py segurança    # analisa a palavra que você informar
python3 palavra.py --teste      # roda os testes internos
```

## O que o programa faz

- Normaliza a palavra (minúsculas, sem acentos) antes de analisar
- Conta vogais e consoantes
- Testa palíndromo ignorando acento e maiúsculas
- Embaralha com semente fixa (`seed`), então o jogo é reproduzível
- Tem modo de teste com verificações (`assert`) que imprime `OK` se tudo passar
