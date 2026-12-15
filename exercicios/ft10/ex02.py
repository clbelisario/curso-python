texto = input(" Introduzaum texto: ")
pontuacao = [".", ",", ":", ";", "!", "?"]

# remove os sinais de pontuação
for p in pontuacao:
 texto = texto. replace(p, " ")

 numPalavras = len( texto. split())
print (" Número de palavras:", numPalavras)
