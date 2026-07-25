def es_palindromo(texto):
    texto = texto.lower()
    limpio = " "
    
    for caracter in texto:
        if caracter != " ":
            limpio += caracter
            
    return limpio == limpio[::-1]

entrada = input ("ingrese una frase: ")

resultado = es_palindromo(entrada)
cadena_limpia = entrada.replace(" ", " ").lower()

if resultado:
    print("es un palindromo")
else:
    print("no es palindromo")
    
print("longitud de la cadena limpia:", len(cadena_limpia))          