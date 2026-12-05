# TAREA 3 - ESCENARIO 4
# Analizador de redes eléctricas trifásicas Eastron SDM630

power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

nombres_registros = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia de red": "0x46"
}

limite_consultas = 3
consultas = 0

print("CONSULTA DE REGISTROS - EASTRON SDM630")
print("Puede escribir una direccion o el nombre de la variable.")
print("Ejemplos: 0x00, Voltaje L1, Corriente L1")
print("Tiene un maximo de 3 consultas.\n")

while consultas < limite_consultas:
    entrada = input("Ingrese la direccion o el nombre: ")
    busqueda = entrada.strip().lower()

    direccion = nombres_registros.get(busqueda, busqueda)
    registro = power_sdm.get(direccion)

    if registro is not None:
        nombre = {
            "0x00": "Voltaje L1",
            "0x06": "Corriente L1",
            "0x46": "Frecuencia de red"
        }.get(direccion, "Registro")

        print("\nConsulta exitosa")
        print("Variable:", nombre)
        print("Direccion:", direccion)
        print("Fase:", registro.get("phase"))
        print("Formato:", registro.get("data_format"))
        print("Umbral de alarma:", registro.get("alarm_threshold"))
    else:
        print("\nConsulta no valida.")
        print("No existe un registro con ese dato.")

    consultas += 1
    print("Consultas realizadas:", consultas, "\n")

print("Limite de consultas alcanzado.")
print("Programa finalizado.")
