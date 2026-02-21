texto = "Sitio do pica-pau amarelo  \n 2023"
print(texto)


#Utilizando list comprehension para criar uma nova lista com os 
# caracteres que não são espaços
#for caracter in texto para cada caracter na string texto, 
# se o caracter não for um espaço, ele é adicionado à nova lista caracteres_limpos
caracteres_limpos = [caracter for caracter in texto if not caracter.isspace()]
print("Caracteres sem espaços:", caracteres_limpos)


#Como percorremos a string exatamente uma vez, 
# a complexidade de tempo desse código é O(n), onde n é o número de caracteres na string. A complexidade de espaço é O(n)(Linear), onde n é o número de caracteres que não são espaços, pois estamos armazenando esses caracteres em uma nova lista.
#Código eficiente porque o esforço cresce  
# na mesma proporção que o tamanho do texto.