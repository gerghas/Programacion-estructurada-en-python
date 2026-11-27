"""
unidad2_actividad1_programacion_estructurada.py
====================================
Repositorio consolidado de código para la Actividad 1 - Unidad 2:
"Programación estructurada en Python" (Programación para IA, Curso Propedéutico,
Maestría en Inteligencia Artificial - TecNM / Instituto Tecnológico El Llano
Aguascalientes).

Incluye:
- Etapa 1 (Secciones 2.1 a 2.5): Réplica de ejemplos base de la unidad.
- Etapa 2 (Secciones 2.1 a 2.5): Resolución de ejercicios prácticos.
- Menú interactivo CLI para ejecutar cada sección o ejercicio bajo demanda.

Dependencias externas opcionales (requeridas en secciones de arreglos/gráficas/HTTP):
    pip install numpy matplotlib requests
"""

from __future__ import annotations

import csv
import math
import re
from typing import Callable


# ==============================================================================
# UTILIDADES DE CONSOLA
# ==============================================================================

def leer_entero(mensaje: str) -> int:
    """Lee un número entero desde consola reintentando ante entradas inválidas."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Entrada inválida. Por favor ingrese un número entero.")


def leer_flotante(mensaje: str) -> float:
    """Lee un número decimal (float) desde consola reintentando ante entradas inválidas."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada inválida. Por favor ingrese un número válido.")


# ==============================================================================
# ETAPA 1: RÉPLICA DE EJEMPLOS DE LA UNIDAD 2
# ==============================================================================

# --- 2.1 Funciones ---

def ejemplo_1_1_hola_mundo() -> None:
    """Ejemplo 1.1: Define y ejecuta una función simple sin parámetros."""
    def hola() -> None:
        print("Hola Mundo con funciones")

    hola()


def ejemplo_1_2_operaciones_basicas() -> None:
    """Ejemplo 1.2: Funciones con paso de parámetros para operaciones aritméticas."""
    def suma(n1: int, n2: int) -> int:
        return n1 + n2

    def resta(n1: int, n2: int) -> int:
        return n1 - n2

    def multiplicacion(n1: int, n2: int) -> int:
        return n1 * n2

    def division(n1: int, n2: int) -> float:
        return n1 / n2

    numero1 = leer_entero("Escriba el numero 1, de la operación: ")
    numero2 = leer_entero("Escriba el numero 2, de la operación: ")

    print("La sumatoria de los números proporcionados es: ", suma(numero1, numero2))
    print("La resta de los números proporcionados es: ", resta(numero1, numero2))
    print(
        "La multiplicación de los números proporcionados es: ",
        multiplicacion(numero1, numero2),
    )
    if numero2 != 0:
        print("La division de los números proporcionados es: ", division(numero1, numero2))
    else:
        print("La division no es posible: el divisor es cero.")


# --- 2.2 Sentencias if, else y elif ---

def ejemplo_2_1_validar_credenciales() -> None:
    """Ejemplo 2.1: Validación de usuario y contraseña mediante if-else y operador and."""
    usuario = input("Ingresar el usuario: ")
    contrasena = input("Ingresar la contraseña: ")

    if (usuario == "admin") and (contrasena == "nazgull"):
        print("El usuario y contraseña son válidos")
    else:
        print("El usuario y contraseña No son válidos")


def ejemplo_2_2_clasificar_edad() -> None:
    """Ejemplo 2.2: Clasificación de edad utilizando if, elif y else."""
    edad = leer_entero("¿Cuántos años tiene? ")

    if edad < 0:
        print(f"La persona aún no ha nacido, y su edad es de: {edad}")
    elif 0 <= edad < 18:
        print(f"Usted es menor de edad y su edad es de: {edad}")
    else:
        print(f"Usted es mayor de edad y su edad es de: {edad}")


# --- 2.3 Bucles (for y while) ---

def ejemplo_3_1_factorial_for() -> None:
    """Ejemplo 3.1: Cálculo del factorial de un entero usando un ciclo for."""
    numero = leer_entero("Calcular el factorial del número: ")
    if numero < 0:
        print("El factorial no está definido para números negativos.")
        return

    factorial = 1
    for contador in range(numero):
        factorial = factorial * (contador + 1)

    print(f"El factorial de {numero}, es: ", factorial)


def ejemplo_3_2_numero_positivo_while() -> None:
    """Ejemplo 3.2: Solicita un número positivo repetidamente usando un ciclo while."""
    numero = leer_entero("Escriba un número positivo: ")

    while numero < 0:
        print("¡Ha escrito un número negativo! Inténtelo de nuevo")
        numero = leer_entero("Escriba un número positivo: ")

    print("Gracias por su colaboración")


# --- 2.4 Arreglos con NumPy ---

def ejemplo_4_1_arreglos_numpy() -> None:
    """Ejemplo 4.1: Creación de arreglos 1D y 2D con NumPy."""
    import numpy as np

    arreglo_uni = np.array([1, 2, 3])
    print("Arreglo unidimensional:", arreglo_uni)

    arreglo_bi = np.array([(1, 2, 3), (4, 5, 6)])
    print("Arreglo bidimensional:\n", arreglo_bi)


def ejemplo_4_2_estadisticas_y_csv_numpy() -> None:
    """Ejemplo 4.2: Estadísticos en arreglo 2D, exportación CSV y reimportación."""
    import numpy as np
    from numpy import genfromtxt

    arreglo_bid = np.array([[1, 6], [2, 8]])
    print("Arreglo bidimensional:\n", arreglo_bid)
    print("Suma por columnas (axis=0):", arreglo_bid.sum(axis=0))
    print("Suma por filas (axis=1):", arreglo_bid.sum(axis=1))
    print("Media:", arreglo_bid.mean())
    print("Mediana:", np.median(arreglo_bid))
    print("Desviación estándar:", arreglo_bid.std())
    print("Máximo:", arreglo_bid.max())
    print("Mínimo:", arreglo_bid.min())

    archivo_csv = "mi_archivo.csv"
    np.savetxt(
        archivo_csv,
        arreglo_bid,
        fmt="%.2f",
        delimiter=",",
        header="Columna 1,Columna 2",
    )
    arreglo_importado = genfromtxt(archivo_csv, delimiter=",")
    print("Arreglo importado desde CSV:\n", arreglo_importado)


# --- 2.5 Archivos ---

def ejemplo_5_1_escribir_y_leer_txt() -> None:
    """Ejemplo 5.1: Escritura y lectura línea por línea de un archivo de texto."""
    ruta = "mi_archivo.txt"
    archivo = open(ruta, "w", encoding="utf-8")
    while True:
        texto = input("Escribe una frase y presiona enter (terminar sólo enter): ")
        if not texto:
            break
        archivo.write(texto + "\n")
    archivo.close()

    print("\n--- Contenido leído del archivo ---")
    archivo = open(ruta, "r", encoding="utf-8")
    for linea in archivo.readlines():
        print(linea.rstrip("\n"))
    archivo.close()


def ejemplo_5_2_descargar_web_requests() -> None:
    """Ejemplo 5.2: Descarga un recurso web con requests y lee sus primeras líneas."""
    import requests

    url = "https://www.recursospython.com"
    ruta_html = "mi_archivo.html"
    try:
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()
        with open(ruta_html, "wb") as f:
            f.write(respuesta.content)

        with open(ruta_html, "r", encoding="utf-8", errors="ignore") as archivo:
            for i, linea in enumerate(archivo):
                if i < 5:
                    print(linea.rstrip("\n"))
    except requests.RequestException as exc:
        print(f"Error al descargar el recurso desde {url}: {exc}")


# ==============================================================================
# ETAPA 2: EJERCICIOS A DESARROLLAR
# ==============================================================================

# --- Sección 2.1: Funciones ---

def ejercicio_2_1_1_areas_geometricas() -> None:
    """
    Ejercicio 2.1.1: Calcula áreas de triángulo, rectángulo, círculo,
    cubo (área superficial total 6 * lado^2) y rombo mediante funciones.
    """
    def area_triangulo(base: float, altura: float) -> float:
        return (base * altura) / 2

    def area_rectangulo(base: float, altura: float) -> float:
        return base * altura

    def area_circulo(radio: float) -> float:
        return math.pi * (radio**2)

    def area_cubo(lado: float) -> float:
        return 6 * (lado**2)

    def area_rombo(diagonal_mayor: float, diagonal_menor: float) -> float:
        return (diagonal_mayor * diagonal_menor) / 2

    print(f"Área del triángulo (b=6, h=4): {area_triangulo(6, 4):.2f}")
    print(f"Área del rectángulo (b=8, h=3): {area_rectangulo(8, 3):.2f}")
    print(f"Área del círculo (r=5): {area_circulo(5):.2f}")
    print(f"Área superficial del cubo (l=4): {area_cubo(4):.2f}")
    print(f"Área del rombo (D=10, d=6): {area_rombo(10, 6):.2f}")


def ejercicio_2_1_2_convertir_temperatura() -> None:
    """
    Ejercicio 2.1.2: Convierte un valor numérico en escala 'C', 'F' o 'K'
    y devuelve su equivalencia en las tres escalas.
    """
    def convertir_temperatura(valor: float, escala: str) -> dict[str, float]:
        escala_limpia = escala.strip().upper()
        temp = float(valor)

        if escala_limpia == "C":
            c = temp
            f = (c * 9 / 5) + 32
            k = c + 273.15
        elif escala_limpia == "F":
            f = temp
            c = (f - 32) * 5 / 9
            k = c + 273.15
        elif escala_limpia == "K":
            k = temp
            c = k - 273.15
            f = (c * 9 / 5) + 32
        else:
            raise ValueError("Escala no válida. Use 'C', 'F' o 'K'.")

        return {"C": round(c, 2), "F": round(f, 2), "K": round(k, 2)}

    resultado = convertir_temperatura(25, "C")
    print("Entrada: 25 °C -> Conversiones:", resultado)


def ejercicio_2_1_3_palindromos() -> None:
    """
    Ejercicio 2.1.3: Evalúa si una palabra es palíndroma y filtra una lista
    conservando únicamente los palíndromos.
    """
    def es_palindromo(palabra: str) -> bool:
        limpia = palabra.strip().lower()
        return limpia == limpia[::-1]

    def filtrar_palindromos(lista_palabras: list[str]) -> list[str]:
        palindromos: list[str] = []
        for palabra in lista_palabras:
            if es_palindromo(palabra):
                palindromos.append(palabra)
        return palindromos

    palabras_prueba = ["oso", "python", "Reconocer", "radar", "maquina", "salas"]
    print("Lista original:", palabras_prueba)
    print("Palíndromos encontrados:", filtrar_palindromos(palabras_prueba))


# --- Sección 2.2: Sentencias if, else y elif ---

def ejercicio_2_2_1_salario_por_tramos() -> None:
    """
    Ejercicio 2.2.1: Calcula el salario por tramos:
    - Primeras 40 h: tarifa normal (1x)
    - Siguientes 5 h (41 a 45): tarifa doble (2x)
    - Horas restantes (> 45): tarifa triple (3x)
    """
    def calcular_salario(horas_trabajadas: float, tarifa_hora: float) -> float:
        if horas_trabajadas <= 40:
            return horas_trabajadas * tarifa_hora
        if horas_trabajadas <= 45:
            horas_normales = 40
            horas_dobles = horas_trabajadas - 40
            return (horas_normales * tarifa_hora) + (horas_dobles * tarifa_hora * 2)

        horas_normales = 40
        horas_dobles = 5
        horas_triples = horas_trabajadas - 45
        return (
            (horas_normales * tarifa_hora)
            + (horas_dobles * tarifa_hora * 2)
            + (horas_triples * tarifa_hora * 3)
        )

    horas = leer_flotante("Ingrese el número de horas trabajadas: ")
    tarifa = leer_flotante("Ingrese el salario por hora: ")
    total = calcular_salario(horas, tarifa)
    print(f"El salario total a pagar es: ${total:.2f}")


def ejercicio_2_2_2_comparar_cuadrado() -> None:
    """
    Ejercicio 2.2.2: Compara el segundo número ingresado contra el cuadrado
    del primero e imprime el mensaje correspondiente.
    """
    def comparar_con_cuadrado(primero: float, segundo: float) -> str:
        cuadrado = primero**2
        if segundo == cuadrado:
            return "El segundo es el cuadrado del primero."
        if segundo < cuadrado:
            return "El segundo es menor que el cuadrado del primero."
        return "El segundo es mayor que el cuadrado del primero."

    n1 = leer_flotante("Ingrese el primer número: ")
    n2 = leer_flotante("Ingrese el segundo número: ")
    print(comparar_con_cuadrado(n1, n2))


def ejercicio_2_2_3_desglose_euros() -> None:
    """
    Ejercicio 2.2.3: Calcula el desglose mínimo en billetes y monedas de euros
    para una cantidad entera positiva.
    """
    def desglosar_euros(cantidad: int) -> list[str]:
        if cantidad <= 0:
            return ["Ingrese una cantidad entera positiva en euros."]

        denominaciones = [
            (500, "billete", "billetes"),
            (200, "billete", "billetes"),
            (100, "billete", "billetes"),
            (50, "billete", "billetes"),
            (20, "billete", "billetes"),
            (10, "billete", "billetes"),
            (5, "billete", "billetes"),
            (2, "moneda", "monedas"),
            (1, "moneda", "monedas"),
        ]

        restante = int(cantidad)
        lineas: list[str] = []

        for valor, singular, plural in denominaciones:
            if restante >= valor:
                unidades = restante // valor
                restante = restante % valor
                etiqueta = singular if unidades == 1 else plural
                lineas.append(f"{unidades} {etiqueta} de {valor} euros.")

        return lineas

    monto = leer_entero("Ingrese la cantidad exacta en euros: ")
    for linea in desglosar_euros(monto):
        print(linea)


# --- Sección 2.3: Bucles (for y while) ---

def ejercicio_2_3_1_progresion_4_en_4() -> None:
    """Ejercicio 2.3.1: Genera 100 números de 4 en 4 a partir del 3."""
    def generar_progresion(inicio: int, paso: int, cantidad: int) -> list[int]:
        secuencia: list[int] = []
        actual = inicio
        contador = 0
        while contador < cantidad:
            secuencia.append(actual)
            actual += paso
            contador += 1
        return secuencia

    numeros = generar_progresion(inicio=3, paso=4, cantidad=100)
    print("Primeros 10 números:", numeros[:10])
    print("Últimos 5 números:", numeros[-5:])
    print("Total generados:", len(numeros))


def ejercicio_2_3_2_descendente_y_ascendente() -> None:
    """Ejercicio 2.3.2: Muestra 20 números en orden descendente y luego ascendente."""
    def mostrar_desc_y_asc(n: int = 20) -> None:
        print("Orden descendente:")
        for i in range(n, 0, -1):
            print(i, end=" ")
        print("\n\nOrden ascendente:")
        for i in range(1, n + 1):
            print(i, end=" ")
        print()

    mostrar_desc_y_asc(20)


def ejercicio_2_3_3_primeros_50_primos() -> None:
    """Ejercicio 2.3.3: Calcula y muestra los primeros 50 números primos."""
    def es_primo(num: int) -> bool:
        if num < 2:
            return False
        limite = math.isqrt(num)
        for divisor in range(2, limite + 1):
            if num % divisor == 0:
                return False
        return True

    def primeros_primos(cantidad: int) -> list[int]:
        primos: list[int] = []
        candidato = 2
        while len(primos) < cantidad:
            if es_primo(candidato):
                primos.append(candidato)
            candidato += 1
        return primos

    lista_50_primos = primeros_primos(50)
    print("Primeros 50 números primos:")
    for i in range(0, len(lista_50_primos), 10):
        print(lista_50_primos[i : i + 10])


def ejercicio_2_3_4_ordenar_5_numeros() -> None:
    """Ejercicio 2.3.4: Solicita 5 números al usuario y los muestra ordenados."""
    def ordenar_numeros(numeros: list[float]) -> list[float]:
        return sorted(numeros)

    entradas: list[float] = []
    for i in range(1, 6):
        entradas.append(leer_flotante(f"Ingrese el número {i} de 5: "))

    print("Números ingresados:", entradas)
    print("Números ordenados (ascendente):", ordenar_numeros(entradas))


# --- Sección 2.4: Arreglos con NumPy ---

def ejercicio_2_4_1_calificaciones_y_barras() -> None:
    """
    Ejercicio 2.4.1: Genera 10 calificaciones (0-100) en un arreglo NumPy,
    calcula el promedio general y guarda una gráfica de barras.
    """
    import matplotlib.pyplot as plt
    import numpy as np

    rng = np.random.default_rng(seed=42)
    calificaciones = rng.integers(low=0, high=101, size=10)
    promedio = float(np.mean(calificaciones))

    print("Calificaciones de los 10 alumnos:", calificaciones)
    print(f"Promedio general: {promedio:.2f}")

    alumnos = [f"Alumno {i + 1}" for i in range(len(calificaciones))]
    plt.figure(figsize=(9, 4.5))
    plt.bar(alumnos, calificaciones, color="#1f4e78")
    plt.axhline(promedio, color="#c00000", linestyle="--", label=f"Promedio ({promedio:.2f})")
    plt.title("Calificaciones individuales de 10 alumnos")
    plt.xlabel("Alumno")
    plt.ylabel("Calificación (0 - 100)")
    plt.ylim(0, 105)
    plt.xticks(rotation=30, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig("grafica_calificaciones.png", dpi=150)
    plt.close()
    print("Gráfica guardada en 'grafica_calificaciones.png'.")


def ejercicio_2_4_2_temperaturas_csv() -> None:
    """
    Ejercicio 2.4.2: Convierte 7 temperaturas de °C a °F, las exporta a
    'temperaturas.csv' y muestra su contenido en consola.
    """
    import numpy as np

    temps_c = np.array([18.5, 20.0, 22.3, 21.8, 19.4, 23.1, 20.7], dtype=float)
    temps_f = (temps_c * 9 / 5) + 32
    tabla_temps = np.column_stack((temps_c, temps_f))

    ruta_csv = "temperaturas.csv"
    np.savetxt(
        ruta_csv,
        tabla_temps,
        fmt="%.2f",
        delimiter=",",
        header="Celsius,Fahrenheit",
        comments="",
    )

    print(f"Contenido leído desde {ruta_csv}:")
    with open(ruta_csv, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            print(linea.rstrip("\n"))


def ejercicio_2_4_3_dispersion_aleatorios() -> None:
    """
    Ejercicio 2.4.3: Genera dos arreglos de 30 aleatorios ([1,50] y [10,100])
    y genera un diagrama de dispersión.
    """
    import matplotlib.pyplot as plt
    import numpy as np

    rng = np.random.default_rng(seed=101)
    x = rng.integers(low=1, high=51, size=30)
    y = rng.integers(low=10, high=101, size=30)

    print("Arreglo 1 (1 a 50):", x)
    print("Arreglo 2 (10 a 100):", y)

    plt.figure(figsize=(8, 5))
    plt.scatter(x, y, color="#2b6cb0", alpha=0.85, edgecolors="black")
    plt.title("Diagrama de dispersión entre dos arreglos aleatorios")
    plt.xlabel("Arreglo 1 (1 - 50)")
    plt.ylabel("Arreglo 2 (10 - 100)")
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig("dispersion_aleatorios.png", dpi=150)
    plt.close()
    print("Diagrama de dispersión guardado en 'dispersion_aleatorios.png'.")


def ejercicio_2_4_4_dataset_edades_csv() -> None:
    """
    Ejercicio 2.4.4: Lee un CSV con columnas 'Nombre' y 'Edad', carga las edades
    en un arreglo NumPy y muestra máximo, mínimo y promedio.
    """
    import numpy as np

    ruta_csv = "dataset_edades.csv"
    with open(ruta_csv, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["Nombre", "Edad"])
        escritor.writerows(
            [
                ["Ana", 24],
                ["Luis", 31],
                ["Sofía", 27],
                ["Carlos", 22],
                ["Elena", 29],
            ]
        )

    edades_lista: list[float] = []
    with open(ruta_csv, "r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            edades_lista.append(float(fila["Edad"]))

    edades = np.array(edades_lista)
    print("Edades cargadas en NumPy:", edades)
    print(f"Edad máxima: {np.max(edades):.0f}")
    print(f"Edad mínima: {np.min(edades):.0f}")
    print(f"Edad promedio: {np.mean(edades):.2f}")


def ejercicio_2_4_5_conteo_palabras_csv() -> None:
    """
    Ejercicio 2.4.5: Pide 5 oraciones, cuenta las palabras de cada una en arreglos,
    grafica en barras y exporta los resultados a 'conteo_palabras.csv'.
    """
    import matplotlib.pyplot as plt
    import numpy as np

    oraciones_lista: list[str] = []
    for i in range(1, 6):
        oracion = input(f"Ingrese la oración {i} de 5: ").strip()
        oraciones_lista.append(oracion)

    oraciones = np.array(oraciones_lista, dtype=object)
    conteos = np.array([len(frase.split()) for frase in oraciones], dtype=int)

    for idx, (frase, total_palabras) in enumerate(zip(oraciones, conteos), start=1):
        print(f"Oración {idx}: {total_palabras} palabras -> '{frase}'")

    etiquetas = [f"Oración {i}" for i in range(1, len(conteos) + 1)]
    plt.figure(figsize=(8, 4.5))
    plt.bar(etiquetas, conteos, color="#2e7d32")
    plt.title("Número de palabras por oración")
    plt.xlabel("Oración")
    plt.ylabel("Cantidad de palabras")
    plt.tight_layout()
    plt.savefig("conteo_palabras.png", dpi=150)
    plt.close()

    ruta_csv = "conteo_palabras.csv"
    with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo_csv:
        escritor = csv.writer(archivo_csv)
        escritor.writerow(["Oracion", "Numero_de_palabras"])
        for frase, total_palabras in zip(oraciones, conteos):
            escritor.writerow([frase, int(total_palabras)])

    print(f"Gráfica guardada en 'conteo_palabras.png' y CSV en '{ruta_csv}'.")


# --- Sección 2.5: Archivos ---

def ejercicio_2_5_1_contar_caracteres() -> None:
    """
    Ejercicio 2.5.1: Cuenta el total de caracteres de un archivo de texto
    (incluyendo saltos de línea).
    """
    def contar_caracteres_archivo(nombre_archivo: str) -> int:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
        return len(contenido)

    nombre = input("Ingrese el nombre del archivo de texto: ").strip()
    try:
        total = contar_caracteres_archivo(nombre)
        print(f"El archivo '{nombre}' tiene {total} caracteres (incluyendo saltos de línea).")
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{nombre}'.")


def ejercicio_2_5_2_buscar_palabra() -> None:
    """
    Ejercicio 2.5.2: Verifica si una palabra aparece en un archivo de texto
    y cuántas veces ocurre.
    """
    def buscar_palabra_en_archivo(nombre_archivo: str, palabra: str) -> tuple[bool, int]:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            texto = archivo.read()

        patron = rf"\b{re.escape(palabra)}\b"
        coincidencias = re.findall(patron, texto, flags=re.IGNORECASE)
        cantidad = len(coincidencias)
        return cantidad > 0, cantidad

    nombre = input("Ingrese el nombre del archivo: ").strip()
    palabra_buscada = input("Ingrese la palabra a buscar: ").strip()

    try:
        existe, veces = buscar_palabra_en_archivo(nombre, palabra_buscada)
        if existe:
            print(f"La palabra '{palabra_buscada}' SÍ aparece en '{nombre}' ({veces} veces).")
        else:
            print(f"La palabra '{palabra_buscada}' NO aparece en '{nombre}'.")
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{nombre}'.")


def ejercicio_2_5_3_lineas_numeradas() -> None:
    """
    Ejercicio 2.5.3: Muestra cada línea de un archivo de texto precedida por
    su número de línea.
    """
    def mostrar_lineas_numeradas(nombre_archivo: str) -> None:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            for num_linea, linea in enumerate(archivo, start=1):
                print(f"{num_linea}: {linea.rstrip('\n')}")

    nombre = input("Ingrese el nombre del archivo de texto: ").strip()
    try:
        mostrar_lineas_numeradas(nombre)
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{nombre}'.")


# ==============================================================================
# MENÚ PRINCIPAL INTERACTIVO
# ==============================================================================

ACCIONES: dict[str, tuple[str, Callable[[], None]]] = {
    "1": ("Etapa 1 - Ejemplo 1.1: Función simple Hola()", ejemplo_1_1_hola_mundo),
    "2": ("Etapa 1 - Ejemplo 1.2: Operaciones básicas con parámetros", ejemplo_1_2_operaciones_basicas),
    "3": ("Etapa 1 - Ejemplo 2.1: Validar usuario y contraseña (if-else)", ejemplo_2_1_validar_credenciales),
    "4": ("Etapa 1 - Ejemplo 2.2: Clasificar edad (if-elif-else)", ejemplo_2_2_clasificar_edad),
    "5": ("Etapa 1 - Ejemplo 3.1: Factorial con ciclo for", ejemplo_3_1_factorial_for),
    "6": ("Etapa 1 - Ejemplo 3.2: Número positivo con ciclo while", ejemplo_3_2_numero_positivo_while),
    "7": ("Etapa 1 - Ejemplo 4.1: Arreglos 1D y 2D con NumPy", ejemplo_4_1_arreglos_numpy),
    "8": ("Etapa 1 - Ejemplo 4.2: Estadísticos y CSV con NumPy", ejemplo_4_2_estadisticas_y_csv_numpy),
    "9": ("Etapa 1 - Ejemplo 5.1: Escribir y leer archivo .txt", ejemplo_5_1_escribir_y_leer_txt),
    "10": ("Etapa 1 - Ejemplo 5.2: Descargar web con requests", ejemplo_5_2_descargar_web_requests),
    "11": ("Etapa 2 (2.1) - Ejercicio 1: Cálculo de áreas", ejercicio_2_1_1_areas_geometricas),
    "12": ("Etapa 2 (2.1) - Ejercicio 2: Conversión de temperatura", ejercicio_2_1_2_convertir_temperatura),
    "13": ("Etapa 2 (2.1) - Ejercicio 3: Detección y filtrado de palíndromos", ejercicio_2_1_3_palindromos),
    "14": ("Etapa 2 (2.2) - Ejercicio 1: Salario por tramos de horas", ejercicio_2_2_1_salario_por_tramos),
    "15": ("Etapa 2 (2.2) - Ejercicio 2: Comparar segundo vs cuadrado del primero", ejercicio_2_2_2_comparar_cuadrado),
    "16": ("Etapa 2 (2.2) - Ejercicio 3: Desglose mínimo en euros", ejercicio_2_2_3_desglose_euros),
    "17": ("Etapa 2 (2.3) - Ejercicio 1: 100 números de 4 en 4 desde 3", ejercicio_2_3_1_progresion_4_en_4),
    "18": ("Etapa 2 (2.3) - Ejercicio 2: 20 números descendente y ascendente", ejercicio_2_3_2_descendente_y_ascendente),
    "19": ("Etapa 2 (2.3) - Ejercicio 3: Primeros 50 números primos", ejercicio_2_3_3_primeros_50_primos),
    "20": ("Etapa 2 (2.3) - Ejercicio 4: Solicitar 5 números y ordenarlos", ejercicio_2_3_4_ordenar_5_numeros),
    "21": ("Etapa 2 (2.4) - Ejercicio 1: Promedio y gráfica de calificaciones", ejercicio_2_4_1_calificaciones_y_barras),
    "22": ("Etapa 2 (2.4) - Ejercicio 2: Exportar temperaturas a CSV", ejercicio_2_4_2_temperaturas_csv),
    "23": ("Etapa 2 (2.4) - Ejercicio 3: Dispersión de dos arreglos aleatorios", ejercicio_2_4_3_dispersion_aleatorios),
    "24": ("Etapa 2 (2.4) - Ejercicio 4: Dataset CSV Nombre/Edad con NumPy", ejercicio_2_4_4_dataset_edades_csv),
    "25": ("Etapa 2 (2.4) - Ejercicio 5: Conteo de palabras, gráfica y CSV", ejercicio_2_4_5_conteo_palabras_csv),
    "26": ("Etapa 2 (2.5) - Ejercicio 1: Contar caracteres en archivo .txt", ejercicio_2_5_1_contar_caracteres),
    "27": ("Etapa 2 (2.5) - Ejercicio 2: Buscar palabra y contar ocurrencias", ejercicio_2_5_2_buscar_palabra),
    "28": ("Etapa 2 (2.5) - Ejercicio 3: Mostrar líneas numeradas de archivo", ejercicio_2_5_3_lineas_numeradas),
}


def mostrar_menu() -> None:
    """Imprime el menú de opciones disponibles."""
    print("\n" + "=" * 72)
    print("UNIDAD 2 - PROGRAMACIÓN ESTRUCTURADA EN PYTHON (EJEMPLOS Y EJERCICIOS)")
    print("=" * 72)
    for clave, (descripcion, _) in ACCIONES.items():
        print(f"{clave:>2}. {descripcion}")
    print(" 0. Salir")
    print("=" * 72)


def main() -> None:
    """Bucle principal del menú interactivo."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (0-28): ").strip()
        if opcion == "0":
            print("Saliendo del programa. ¡Éxito en tu entrega!")
            break

        accion = ACCIONES.get(opcion)
        if accion is None:
            print("Opción no válida. Intente nuevamente.")
            continue

        titulo, funcion = accion
        print(f"\n--- Ejecutando: {titulo} ---")
        try:
            funcion()
        except ModuleNotFoundError as exc:
            print(
                f"Falta instalar una librería requerida ({exc}). "
                "Instale con: pip install numpy matplotlib requests"
            )
        except Exception as exc:
            print(f"Ocurrió un error durante la ejecución: {exc}")


if __name__ == "__main__":
    main()