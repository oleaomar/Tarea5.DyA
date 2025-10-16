def Numeroaltode(lista):
    resultadoM = float('-inf')
    iMayor = 0
    jMayor = 0

    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            producto = lista[i] * lista[j]
            if producto > resultadoM:
                resultadoM = producto
                iMayor = lista[i]
                jMayor = lista[j]

    print("El numero más alto es:", resultadoM, "con la multiplicación de:", iMayor, "y", jMayor, "creo... broma :)")

Numeroaltode([-9, 3, 5, -2, 9, -7, 4, 8, 6])