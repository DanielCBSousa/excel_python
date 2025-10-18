import pandas as pd
import os

arquivo = "dados_atualizados.xlsx"

if os.path.exists(arquivo):
    planilha = pd.read_excel(arquivo)
else:
    planilha = pd.DataFrame(columns=["Nome", "Idade", "Cidade"])

while True:
    nome = input("Digite o nome (ou aperte ENTER para sair): ")
    if nome == "":
        break
    idade = int(input("Digite a idade: "))
    cidade = input("Digite a cidade: ")

    nova_linha = {"Nome": nome, "Idade": idade, "Cidade": cidade}
    planilha = pd.concat([planilha, pd.DataFrame([nova_linha])], ignore_index=True)

    planilha.to_excel(arquivo, index=False)
    print("Dados salvos com sucesso!\n")

print("Programa encerrado.")




