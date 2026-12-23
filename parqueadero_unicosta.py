# -*- coding: utf-8 -*-
"""
===============================================================================
PROYECTO INTEGRADOR - ENTREGA FINAL: SOFTWARE FUNCIONAL COMPLETO (ABP)
Universidad: Corporación Universidad de la Costa (CUC)
Programa:    Ingeniería de Sistemas - Algoritmos y Programación
Grupo:       Parqueadero Unicosta
Sistema:     Control de Acceso y Optimización del Parqueadero UniCosta
Integrantes: Angel Acosta Quintero, Ashell Prada Castro,
             Joshua Sepulveda González, Juan Andrés Montagut,
             Anwar Andres Yunis Ulloa
===============================================================================
"""

CAPACIDAD = 5
HORA_CIERRE = 21    # 9:00 PM
HORA_APERTURA = 6   # 6:00 AM

# ---------- 1. BASE DE DATOS DE USUARIOS ----------
usuarios = {
    "EST001": {"nombre": "Ana",    "tipo": "Estudiante",     "carne_activo": True,  "placa": "ABC123"},
    "EST002": {"nombre": "Luis",   "tipo": "Estudiante",     "carne_activo": True,  "placa": "DEF456"},
    "DOC001": {"nombre": "Marta",  "tipo": "Docente",        "carne_activo": True,  "placa": "GHI789"},
    "ADM001": {"nombre": "Pedro",  "tipo": "Administrativo", "carne_activo": True,  "placa": "JKL012"},
    "VIS001": {"nombre": "Carlos", "tipo": "Visitante",      "carne_activo": True,  "placa": "MNO345"},
    "EST003": {"nombre": "Sofia",  "tipo": "Estudiante",     "carne_activo": False, "placa": "PQR678"}
}

# Arreglo/lista fija inicializada con ciclo for
cupos = []
for i in range(CAPACIDAD):
    cupos.append("LIBRE")

contador = 0  # Acumulador de vehículos dentro del parqueadero


# ---------- 2. FUNCIONES AUXILIARES ----------

def buscar(lista, valor):
    """Recorre la lista con un ciclo for y devuelve el índice donde está el valor (-1 si no está)."""
    for i in range(len(lista)):
        if lista[i] == valor:
            return i
    return -1

def mostrar_estado(cupos, contador):
    """Recorre la lista de cupos y muestra el reporte automatizado de ocupación."""
    print("\n------ ESTADO DEL PARQUEADERO ------")
    for i in range(len(cupos)):
        print("Cupo", i + 1, ":", cupos[i])
    disponibles = len(cupos) - contador
    print("Vehículos dentro:", contador)
    print("Cupos disponibles:", disponibles, "de", len(cupos))
    if disponibles == 0:
        print("🚫 PARQUEADERO LLENO")


# ---------- 3. PROGRAMA PRINCIPAL ----------

print("🚗 ¡Bienvenido al sistema de parqueadero UniCosta! ")

opcion = ""
while opcion != "0":
    print("\n1. Ingreso de vehículo (con QR)")
    print("2. Salida de vehículo (sin QR)")
    print("3. Ver estado del parqueadero")
    print("0. Apagar sistema")
    opcion = input("Elige una opción: ").strip()

    # ---------------- INGRESO ----------------
    if opcion == "1":
        print("\n--- INGRESO ---")

        if contador >= CAPACIDAD:
            print("❌ Parqueadero lleno. Barrera cerrada.")
        else:
            codigo = ""
            intentos = 0
            # Ciclo while con condición compuesta (and) para límite de 3 intentos
            while codigo not in usuarios and intentos < 3:
                codigo = input("Escanea el código QR (ej: EST001): ").strip().upper()
                if codigo not in usuarios:
                    intentos = intentos + 1
                    print("⚠️ No se pudo leer el QR o no está registrado. Intento", intentos, "de 3")

            if codigo not in usuarios:
                print("🚫 Acceso denegado. Pase a verificación manual con el personal de seguridad.")
            else:
                usuario = usuarios[codigo]
                nombre = usuario["nombre"]
                tipo = usuario["tipo"]
                placa = usuario["placa"]

                print("Usuario:", nombre, "-", tipo, "- Placa:", placa)

                if usuario["carne_activo"] == False:
                    print("🚫 Carné no vigente. Ingreso denegado.")
                elif buscar(cupos, placa) != -1:
                    print("🚫 Este vehículo ya se encuentra dentro del parqueadero.")
                else:
                    # REGLA DE HORARIO CON VALIDACIÓN DE DATOS
                    permitido = True
                    if tipo != "Administrativo":
                        hora = -1
                        while hora < 0 or hora > 23:
                            entrada_hora = input("¿Qué hora es? (0-23): ").strip()
                            if entrada_hora.isdigit() and 0 <= int(entrada_hora) <= 23:
                                hora = int(entrada_hora)
                            else:
                                print("⚠️ Hora inválida. Ingrese un número entero entre 0 y 23.")

                        if hora >= HORA_CIERRE or hora < HORA_APERTURA:
                            permitido = False
                            print("🚫 Parqueadero cerrado (fuera del horario permitido de 6:00 am a 9:00 pm).")
                    else:
                        print("ℹ️ Personal administrativo: Acceso sin restricciones de horario.")

                    if permitido:
                        puesto = buscar(cupos, "LIBRE")
                        cupos[puesto] = placa
                        contador = contador + 1
                        print("✅ Ingreso autorizado. Barrera abierta. Cupo asignado:", puesto + 1)
                        print("Cupos disponibles:", CAPACIDAD - contador)

    # ---------------- SALIDA ----------------
    elif opcion == "2":
        print("\n--- SALIDA ---")
        if contador == 0:
            print("No hay vehículos dentro del parqueadero.")
        else:
            placa = input("Placa del vehículo que sale: ").strip().upper()
            puesto = buscar(cupos, placa)
            if puesto == -1:
                print("Esa placa no está registrada dentro del parqueadero.")
            else:
                cupos[puesto] = "LIBRE"
                contador = contador - 1
                print("✅ Salida registrada. Barrera abierta.")
                print("Cupos disponibles:", CAPACIDAD - contador)

    # ---------------- ESTADO ----------------
    elif opcion == "3":
        mostrar_estado(cupos, contador)

    elif opcion != "0":
        print("Opción no válida, intenta de nuevo.")

print("\nSistema apagado. ¡Hasta luego!")
