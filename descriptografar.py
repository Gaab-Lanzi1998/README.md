# IMPORTAR BIBLIOTECAS
from cryptography.fernet import Fernet
import os

#1. Carregar a chave do arquivo chave.key
def carregar_chave():
    return open("chave.key", "rb").read()

#2. Descriptografar arquivos
def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
        dados_descriptografar = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografar)

#3. Encontrar arquivos criptografados no diretório atual e descriptografá-los
def encontrar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "ransoware.py" and not nome.endswith("key"):
                lista.append(caminho)
    return lista

#4.Função principal para descriptografar arquivos
def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("test_files")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
        print(f"Arquivo descriptografado: {arquivo}")

if __name__ == "__main__":
    main()
