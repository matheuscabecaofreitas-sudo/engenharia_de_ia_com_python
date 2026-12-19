"""
# PROJETO 2 — CHAT COM MEMÓRIA PERSISTENTE

## Criar um programa que simula um chat via terminal entre o usuário e um sistema.

## O programa deve:
- Ler um histórico de mensagens salvo em arquivo `.txt` no início da execução
- Exibir todo o histórico no terminal antes de iniciar a nova conversa
- Entrar em um loop contínuo de conversa
- Receber mensagens do usuário
- Gerar uma resposta simples e determinística do sistema (sem uso de IA)
- Encerrar a conversa quando o usuário digitar "/stop"

## Regras obrigatórias:
- Cada mensagem do usuário e cada resposta do sistema devem ser salvas em uma nova linha do arquivo `.txt`
- O programa não pode perder o histórico ao ser encerrado
- O histórico deve ser reaproveitado em execuções futuras
- Dicionários para representar mensagens (ex: {"role": "human", "content": "..."} )
"""



print("=====HISTORICO=====")
with open(".\Modulo2\historico.txt","r") as arquivo:
    historico = arquivo.read()
print(historico)
print("="*15)


entrada_usuario = input("Chat: ")


print(entrada_usuario)
while entrada_usuario.strip().lower() != ("/sair"):
    resposta_ia = f"{entrada_usuario[:5]}"  
    print(resposta_ia)

    with open(".\Modulo2\historico.txt", "a") as arquivo:
        arquivo.write(f"{entrada_usuario} \n {resposta_ia}")

    entrada_usuario = input("Chat: ")

#with open("historico.txt","r") as arquivo:
   # historico = arquivo.read()
  #  print(historico)