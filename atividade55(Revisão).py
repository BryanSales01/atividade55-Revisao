# Peça ao usuário uma palavra e exiba-a invertida, sem usar [::-1].
# Dica: utilize um for percorrendo de trás para frente ou reversed().

frase = str(input("Digite uma palavra: "))
frase_inv = "".join(reversed(frase))
print(frase_inv)