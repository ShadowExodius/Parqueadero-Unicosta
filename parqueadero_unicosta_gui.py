    # -*- coding: utf-8 -*-
"""
===============================================================================
PROYECTO INTEGRADOR - ENTREGA FINAL: SOFTWARE FUNCIONAL COMPLETO (ABP)
Universidad: Corporación Universidad de la Costa (CUC)
Programa:    Ingeniería de Sistemas - Algoritmos y Programación
Grupo:       Parqueadero Unicosta
Sistema:     Control de Acceso y Optimización del Parqueadero UniCosta (GUI)
Integrantes: Angel Acosta Quintero, Ashell Prada Castro,
             Joshua Sepulveda González, Juan Andrés Montagut,
             Anwar Andres Yunis Ulloa
===============================================================================
"""

import tkinter as tk
from tkinter import messagebox

CAPACIDAD = 5
HORA_CIERRE = 21    # 9:00 PM
HORA_APERTURA = 6   # 6:00 AM

# ---------- 1. BASE DE DATOS DE USUARIOS (MISMA DEL ARCHIVO BASE) ----------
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

contador = 0   # Acumulador de vehículos dentro del parqueadero
intentos = 0   # Contador de intentos fallidos de lectura QR


# ---------- 2. FUNCIONES AUXILIARES Y LÓGICA ----------

def buscar(lista, valor):
    """Recorre la lista con un ciclo for y devuelve el índice donde está el valor (-1 si no está)."""
    for i in range(len(lista)):
        if lista[i] == valor:
            return i
    return -1

def actualizar_pantalla():
    """Recorre la lista cupos con un ciclo for y actualiza los 5 recuadros visuales."""
    for i in range(len(cupos)):
        if cupos[i] == "LIBRE":
            etiquetas_cupos[i].config(text="Cupo " + str(i + 1) + "\nLIBRE", bg="#D4EFDF", fg="#1E8449")
        else:
            etiquetas_cupos[i].config(text="Cupo " + str(i + 1) + "\n" + cupos[i], bg="#FADBD8", fg="#922B21")

    disponibles = CAPACIDAD - contador
    lbl_resumen.config(text="Vehículos dentro: " + str(contador) + "  |  Cupos disponibles: " + str(disponibles) + " de " + str(CAPACIDAD))

def registrar_ingreso():
    """Valida las reglas de negocio e ingresa el vehículo en el primer cupo LIBRE."""
    global contador, intentos

    if contador >= CAPACIDAD:
        lbl_mensaje.config(text="❌ Parqueadero lleno. Barrera cerrada.", fg="#C0392B")
        return

    codigo = entrada_qr.get().strip().upper()
    entrada_hora = entrada_hora_txt.get().strip()

    # Validación de código QR con límite de 3 intentos
    if codigo not in usuarios:
        intentos = intentos + 1
        if intentos < 3:
            lbl_mensaje.config(text="⚠️ QR no registrado. Intento " + str(intentos) + " de 3.", fg="#D35400")
        else:
            lbl_mensaje.config(text="🚫 Acceso denegado (3 intentos). Pase a seguridad.", fg="#C0392B")
            intentos = 0
        return

    intentos = 0  # Reinicia intentos al leer un QR válido
    usuario = usuarios[codigo]
    nombre = usuario["nombre"]
    tipo = usuario["tipo"]
    placa = usuario["placa"]

    if usuario["carne_activo"] == False:
        lbl_mensaje.config(text="🚫 " + nombre + ": Carné no vigente. Ingreso denegado.", fg="#C0392B")
    elif buscar(cupos, placa) != -1:
        lbl_mensaje.config(text="🚫 El vehículo " + placa + " ya está dentro del parqueadero.", fg="#C0392B")
    else:
        permitido = True
        if tipo != "Administrativo":
            if not (entrada_hora.isdigit() and 0 <= int(entrada_hora) <= 23):
                lbl_mensaje.config(text="⚠️ Hora inválida. Ingrese un número entero entre 0 y 23.", fg="#D35400")
                return
            hora = int(entrada_hora)
            if hora >= HORA_CIERRE or hora < HORA_APERTURA:
                permitido = False
                lbl_mensaje.config(text="🚫 Parqueadero cerrado (horario permitido: 6:00 a 21:00).", fg="#C0392B")

        if permitido:
            puesto = buscar(cupos, "LIBRE")
            cupos[puesto] = placa
            contador = contador + 1
            entrada_qr.delete(0, tk.END)
            entrada_hora_txt.delete(0, tk.END)
            lbl_mensaje.config(
                text="✅ Ingreso autorizado a " + nombre + " (" + tipo + "). Cupo asignado: " + str(puesto + 1),
                fg="#1E8449"
            )
            actualizar_pantalla()

def registrar_salida():
    """Busca la placa con buscar(cupos, placa) y libera el cupo."""
    global contador

    if contador == 0:
        lbl_mensaje.config(text="⚠️ No hay vehículos dentro del parqueadero.", fg="#D35400")
        return

    placa = entrada_placa.get().strip().upper()
    puesto = buscar(cupos, placa)

    if puesto == -1:
        lbl_mensaje.config(text="❌ La placa '" + placa + "' no está registrada adentro.", fg="#C0392B")
    else:
        cupos[puesto] = "LIBRE"
        contador = contador - 1
        entrada_placa.delete(0, tk.END)
        lbl_mensaje.config(text="✅ Salida registrada (" + placa + "). Cupo " + str(puesto + 1) + " liberado.", fg="#1E8449")
        actualizar_pantalla()


# ---------- 3. INTERFAZ GRÁFICA (TKINTER NATIVO) ----------

ventana = tk.Tk()
ventana.title("Sistema de Parqueadero UniCosta - Ingeniería de Sistemas")
ventana.geometry("680x450")
ventana.configure(bg="#F8F9F9")
ventana.resizable(False, False)

# Encabezado institucional
tk.Label(
    ventana, text="🚗 CONTROL DE ACCESO - PARQUEADERO UNICOSTA",
    font=("Arial", 14, "bold"), bg="#9B1B1B", fg="white", pady=10
).pack(fill="x")

# Panel de formularios (Ingreso y Salida)
frame_formularios = tk.Frame(ventana, bg="#F8F9F9", pady=12)
frame_formularios.pack()

# --- Columna Izquierda: Ingreso con QR ---
frame_ingreso = tk.LabelFrame(frame_formularios, text=" 1. Ingreso de Vehículo (con QR) ", font=("Arial", 10, "bold"), bg="white", padx=12, pady=10)
frame_ingreso.grid(row=0, column=0, padx=10)

tk.Label(frame_ingreso, text="Código QR (ej: EST001):", bg="white").grid(row=0, column=0, sticky="w", pady=3)
entrada_qr = tk.Entry(frame_ingreso, width=16, font=("Arial", 10))
entrada_qr.grid(row=0, column=1, pady=3, padx=5)

tk.Label(frame_ingreso, text="Hora actual (0-23):", bg="white").grid(row=1, column=0, sticky="w", pady=3)
entrada_hora_txt = tk.Entry(frame_ingreso, width=16, font=("Arial", 10))
entrada_hora_txt.grid(row=1, column=1, pady=3, padx=5)

tk.Button(
    frame_ingreso, text="Registrar Ingreso", command=registrar_ingreso,
    bg="#1E8449", fg="white", font=("Arial", 9, "bold"), width=22
).grid(row=2, column=0, columnspan=2, pady=8)

# --- Columna Derecha: Salida sin QR ---
frame_salida = tk.LabelFrame(frame_formularios, text=" 2. Salida de Vehículo (sin QR) ", font=("Arial", 10, "bold"), bg="white", padx=12, pady=10)
frame_salida.grid(row=0, column=1, padx=10, sticky="n")

tk.Label(frame_salida, text="Placa que sale (ej: ABC123):", bg="white").grid(row=0, column=0, sticky="w", pady=3)
entrada_placa = tk.Entry(frame_salida, width=16, font=("Arial", 10))
entrada_placa.grid(row=0, column=1, pady=3, padx=5)

tk.Label(frame_salida, text="(No requiere código QR)", fg="gray", bg="white", font=("Arial", 8)).grid(row=1, column=0, columnspan=2, pady=3)

tk.Button(
    frame_salida, text="Registrar Salida", command=registrar_salida,
    bg="#9B1B1B", fg="white", font=("Arial", 9, "bold"), width=22
).grid(row=2, column=0, columnspan=2, pady=8)

# Mensaje de respuesta / validación en vivo
lbl_mensaje = tk.Label(ventana, text="Bienvenido. Ingrese un código QR o una placa para operar.", font=("Arial", 10, "bold"), bg="#F8F9F9", fg="#2C3E50", pady=6)
lbl_mensaje.pack()

# Panel visual de los 5 cupos (Arreglo cupos)
tk.Label(ventana, text="3. Estado del Parqueadero en Tiempo Real (Lista cupos[0..4])", font=("Arial", 10, "bold"), bg="#F8F9F9").pack(pady=4)

frame_cupos = tk.Frame(ventana, bg="#F8F9F9")
frame_cupos.pack(pady=5)

etiquetas_cupos = []
for i in range(CAPACIDAD):
    lbl = tk.Label(frame_cupos, text="", width=12, height=3, font=("Consolas", 10, "bold"), relief="ridge", bd=2)
    lbl.grid(row=0, column=i, padx=6)
    etiquetas_cupos.append(lbl)

lbl_resumen = tk.Label(ventana, text="", font=("Arial", 11, "bold"), bg="#F8F9F9", pady=8)
lbl_resumen.pack()

tk.Button(ventana, text="0. Apagar Sistema", command=ventana.destroy, bg="#566573", fg="white", font=("Arial", 9, "bold"), width=18).pack(pady=4)

actualizar_pantalla()
ventana.mainloop()
