# ============================================================================
# TEORIA DESTE MÓDULO:
# Acesse o Google Colab com todo o conteúdo teórico em:
# https://colab.research.google.com/drive/12byCah1WbnHsSdnsfnArDkm_UVfOIZ4t?usp=sharing
# ============================================================================

"""
# PROJETO 1 — PROMPT PACKER (BÁSICO)

## Criar um programa que recebe (via terminal):
- role
- tom de voz
- tarefa
- número máximo de palavras

## Regras obrigatórias:
- O programa deve montar um prompt final usando f-strings, no formato:
  - Role: ...
  - Tom de voz: ...
  - Tarefa: ...
  - Instruções: ...
- O programa deve estimar a quantidade de palavras do prompt final usando a heurística:
  - 1 palavra ≈ 6.11 caracteres
- O programa deve checar se a quantidade estimada de palavras ficou dentro de uma faixa aceitável:
  - entre (máximo de palavras - 10) e (máximo de palavras + 10)

## Esse programa deve retornar:
- prompt final (string)
- quantidade de palavras estimada (float ou int)
- está dentro do intervalo aceitável? (bool)
"""
#recebendo entradas dos usuarios
role = input("digite o cargo da ia: ")
tom_de_voz = input("digite o tom de voz da ia: ")
tarefa = input("digite a tarefa da ia: ")
numero_maximo_palavras = int(input("digite o numero maximo de palavras: "))


#criando prompt
prompt_final = (f"Você é um assistente que atua como um {role}, você deve responder com o tom de voz {tom_de_voz}, quero que faça {tarefa} com no maximo {numero_maximo_palavras} palavras")
palavras_estimadas = len(prompt_final)/6.11

#dentro do intervalo
dentro_intervalo = numero_maximo_palavras - 10 <= palavras_estimadas >= numero_maximo_palavras + 10

#retornando
print(prompt_final)
print(palavras_estimadas)
print(dentro_intervalo)
