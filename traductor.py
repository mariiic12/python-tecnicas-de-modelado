
braille = {
    "a": " ⠁", "b": "⠃", "c": "⠉", "d": "⠙", "e": "⠑",
    "f": "⠋", "g": "⠛", "h": "⠓", "i": "⠊", "j": "⠚",
    "k": "⠅", "l": "⠇", "m": "⠍", "n": "⠝", "o": "⠕",
    "p": "⠏", "q": "⠟", "r": "⠗", "s": "⠎", "t": "⠞",
    "u": "⠥", "v": "⠧", "w": "⠺", "x": "⠭", "y": "⠽", "z": "⠵",

    "1": "⠼⠁", "2": "⠼⠃", "3": "⠼⠉", "4": "⠼⠙", "5": "⠼⠑",
    "6": "⠼⠋", "7": "⠼⠛", "8": "⠼⠓", "9": "⠼⠊", "0": "⠼⠚",

    " ": " "
}

def traducir_a_braille(texto):
    traduccion = ""

    for letra in texto:
     if letra in braille:
        traduccion += braille[letra]
    else: 
        traduccion += "?" 
    return traduccion 

    
    
texto = input("Ingrese una frase, palabra, letra o numero: ").lower()
resultado = traducir_a_braille(texto)

        
print("\nTraducción a braille:")
print(resultado)

archivo = open("traduccion_braille.txt", "w", encoding="utf-8")
archivo.write("Texto original: " + texto + "\n")
archivo.write("Braille: " + resultado)
archivo.close()

print("La traducción también fue guardada en 'traduccion_braille.txt'")
