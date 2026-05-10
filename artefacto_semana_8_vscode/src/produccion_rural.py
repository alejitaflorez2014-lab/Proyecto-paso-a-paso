"""
Mini sistema de produccion rural
Semana 8 - Ejercicios practicos de logica y resolucion de problemas

Este programa permite registrar la produccion de leche y maiz durante varios dias.
Luego calcula totales, promedios y genera alertas si la produccion promedio es baja.

El codigo esta escrito de manera sencilla para que los estudiantes puedan leerlo,
ejecutarlo, comprenderlo y mejorarlo.
"""

from pathlib import Path


def pedir_numero_positivo(mensaje):
    """
    Pide un numero al usuario y valida que no sea negativo.

    Parametro:
        mensaje: texto que se muestra al usuario.

    Retorna:
        Un numero decimal mayor o igual a cero.
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("Error: el valor no puede ser negativo. Intente de nuevo.")
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un numero valido. Intente de nuevo.")


def pedir_entero_positivo(mensaje):
    """
    Pide un numero entero positivo al usuario.

    Retorna:
        Un entero mayor o igual a cero.
    """
    while True:
        valor = pedir_numero_positivo(mensaje)
        if valor.is_integer():
            return int(valor)
        print("Error: debe ingresar un numero entero. Intente de nuevo.")


def registrar_produccion(dias):
    """
    Registra la produccion de leche y maiz durante una cantidad de dias.

    Parametro:
        dias: numero de dias que se van a registrar.

    Retorna:
        total_leche y total_maiz.
    """
    total_leche = 0
    total_maiz = 0

    for dia in range(1, dias + 1):
        print("\nDia", dia)
        leche = pedir_numero_positivo("Ingrese litros de leche producidos: ")
        maiz = pedir_numero_positivo("Ingrese kilos de maiz cosechados: ")

        total_leche = total_leche + leche
        total_maiz = total_maiz + maiz

    return total_leche, total_maiz


def mostrar_reporte(dias, total_leche, total_maiz, minimo_leche=8, minimo_maiz=20):
    """
    Calcula promedios y muestra el reporte final.
    Tambien genera alertas si los promedios son bajos.
    """
    promedio_leche = total_leche / dias
    promedio_maiz = total_maiz / dias
    lineas_reporte = [
        "==============================",
        "REPORTE FINAL DE PRODUCCION",
        "==============================",
        f"Dias registrados: {dias}",
        f"Total de leche: {total_leche:g} litros",
        f"Promedio diario de leche: {promedio_leche:g} litros",
        f"Total de maiz: {total_maiz:g} kilos",
        f"Promedio diario de maiz: {promedio_maiz:g} kilos",
        "",
        "Alertas:",
    ]

    print("\n" + "\n".join(lineas_reporte))

    if promedio_leche < minimo_leche:
        mensaje_leche = "- Alerta: la produccion promedio de leche es baja."
    else:
        mensaje_leche = "- La produccion promedio de leche es adecuada."

    if promedio_maiz < minimo_maiz:
        mensaje_maiz = "- Alerta: la produccion promedio de maiz es baja."
    else:
        mensaje_maiz = "- La produccion promedio de maiz es adecuada."

    print(mensaje_leche)
    print(mensaje_maiz)

    lineas_reporte.extend([mensaje_leche, mensaje_maiz])
    return "\n".join(lineas_reporte)


def guardar_reporte(nombre_archivo, reporte):
    """
    Guarda el reporte final en un archivo de texto.
    """
    ruta_archivo = Path(__file__).resolve().parent.parent / nombre_archivo
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        archivo.write(reporte)


def main():
    """
    Funcion principal del programa.
    Organiza el flujo completo de ejecucion.
    """
    print("MINI SISTEMA DE PRODUCCION RURAL")
    print("Este programa registra leche y maiz durante varios dias.")

    dias = pedir_entero_positivo("\nIngrese la cantidad de dias a registrar: ")

    if dias == 0:
        print("No se puede calcular produccion con cero dias.")
        return

    minimo_leche = pedir_numero_positivo(
        "Ingrese el minimo esperado de leche por dia: "
    )
    minimo_maiz = pedir_numero_positivo(
        "Ingrese el minimo esperado de maiz por dia: "
    )

    total_leche, total_maiz = registrar_produccion(dias)
    reporte = mostrar_reporte(
        dias,
        total_leche,
        total_maiz,
        minimo_leche=minimo_leche,
        minimo_maiz=minimo_maiz,
    )
    guardar_reporte("reporte_produccion.txt", reporte)
    print("\nReporte guardado en: reporte_produccion.txt")


if __name__ == "__main__":
    main()
