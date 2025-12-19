import os
import shutil


def organizar_arquivos(pasta):
    if not os.path.exists(pasta):
        print("❌ Pasta não encontrada.")
        return

    for arquivo in os.listdir(pasta):
        caminho_arquivo = os.path.join(pasta, arquivo)

        # Ignora pastas
        if os.path.isdir(caminho_arquivo):
            continue

        extensao = arquivo.split(".")[-1].lower()
        pasta_extensao = os.path.join(pasta, extensao)

        # Cria a pasta se não existir
        os.makedirs(pasta_extensao, exist_ok=True)

        # Move o arquivo
        shutil.move(caminho_arquivo, os.path.join(pasta_extensao, arquivo))

    print("✅ Arquivos organizados com sucesso!")


def main():
    pasta = input("Digite o caminho da pasta para organizar: ")
    organizar_arquivos(pasta)


if __name__ == "__main__":
    main()