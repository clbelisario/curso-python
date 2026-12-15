#a.	Cria o dicionário e faz o respetivo print
notas={
"Aluno A": 10,
"Aluno B": 16,
}

print(notas)

#b.	Acrescenta mais 2 alunos e as respetivas notas
notas.update({"Aluno C": 16.2,"Aluno D": 13.5})
print(notas)
#c.	Remove o Aluno A do dicionário
notas.pop("Aluno A")
print(notas)
#d.	Calcula a média das notas
media=sum(notas.values())/len(notas)
print("A média das notas é: %.2f" %media)
