def imprimir_tabla(encabezados, filas):
    encabezados = [" ".join(str(valor).split()) for valor in encabezados]
    filas = [
        [" ".join(str(valor).split()) for valor in fila]
        for fila in filas
    ]
    anchos = [len(encabezado) for encabezado in encabezados]

    for fila in filas:
        for indice, valor in enumerate(fila):
            anchos[indice] = max(anchos[indice], len(valor))

    def formatear_fila(fila):
        return " | ".join(
            valor.ljust(anchos[indice])
            for indice, valor in enumerate(fila)
        )

    print(formatear_fila(encabezados))
    print("-+-".join("-" * ancho for ancho in anchos))
    for fila in filas:
        print(formatear_fila(fila))
