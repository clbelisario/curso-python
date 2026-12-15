idades=[25, 15, 19, 22, 37, 78, 46, 2, 67]
#a.  Indique quantas pessoas são menores de idade
menores = 0
for i in idades:
    if i < 18:
        menores += 1
print(menores)
#b.  Ordene a lista por ordem decrescente
idades.sort(reverse= True)
#c.  Pede ao utilizador uma idade e verifica se essa idade está na lista.
#- Se estiver faz print("A idade está na lista")

#- Caso contrário faz o print("não existe ninguém com essa idade na lista")
idade_procurada = int(input("Diga a idade: "))

if idade_procurada in idades:
    print("The age is in the list")
else:
    print("There is nobody with this age")
