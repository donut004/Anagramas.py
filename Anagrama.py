def anagrama(cadena1,cadena2):
    c1 = sorted((cadena1.replace(" ", "")).lower())
    c2 = sorted((cadena2.replace(" ", "")).lower())
    if c1 == c2:
        return True
    return False
    #Otro posible metodo, aunque menos eficiente, O(n^2)
    """ for c in c1:
        if not(c1.count(c) == c2.count(c)):
            return False
    return True """

def main():
    print("***Verifica si dos textos son anagramas***")
    texto1 = input("Digite el 1er texto: ")
    texto2 = input("Digite el 2do texto: ")

    if texto1 != "" and texto2 != "":
        if anagrama(texto1,texto2):
            print("Anagramas")
        else:
            print("No son anagramas")
    else:
        print("Ha introducido cadenas vacias")
main()