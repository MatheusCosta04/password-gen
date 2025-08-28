import random
import os

class PassGen:
    def __init__(self):
        self.caminho_arquivo = "senha.txt"

    def iniciar(self):
        site = input("Site/Software: ")
        usuario = input("E-mail/Usuário: ")
        try:
            total_chars = int(input("Quantidade de caracteres: "))
        except ValueError:
            print("Digite um número válido.")
            return

        nova_senha = self.gerar_senha(total_chars)
        print(f"Senha gerada: {nova_senha}")
        self.salvar_senha(site, usuario, nova_senha)

    def gerar_senha(self, total_chars):
        char_list = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890!@#$%^&*"
        chars = random.choices(char_list, k=total_chars)
        new_pass = "".join(chars)
        return new_pass

    def salvar_senha(self, site, usuario, nova_senha):
        if not os.path.exists(self.caminho_arquivo):
            print("Criando arquivo de senhas...")

        with open(self.caminho_arquivo, "a") as arquivo:
            arquivo.write(f"site: {site}, usuario: {usuario}, nova senha: {nova_senha}\n")
        print("Senha salva com sucesso!")


gen = PassGen()
gen.iniciar()