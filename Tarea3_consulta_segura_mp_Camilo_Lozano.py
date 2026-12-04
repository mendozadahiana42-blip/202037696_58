# Paso 4: Script de Consulta Segura MPU
# Autor: Camilo Lozano
# Fecha: 23/10/2026
# Diccionario anidado corregido

registro_mpu = {
    "0x3B": {"register_name": "ACCEL_XOUT_H", "bit_mask": 0xFF, "sampling_rate": 1000},
    "0x3C": {"register_name": "ACCEL_YOU_H"},
    "0x3D": {"register_name": "ACCEL_YOUT_L", "bit_mask": 0xE0, "sampling_rate": 1000},
    "0x6B": {"register_name": "PWR_MGMT_1", "bit_mask": [0x00, 0x40], "sampling_rate": 100}
}


def consultar_registros():
    print("=== SISTEMA DE CONSULTA SEGURA DE REGISTROS ===")
    print("Escriba 'salir' para terminar el programa.\n")

    # Control numérico / contador para limitar intentos y evitar bucles o desbordamientos
    intentos_maximos = 5
    contador_intentos = 0

    while contador_intentos < intentos_maximos:
        contador_intentos += 1
        print(f"Intento {contador_intentos} de {intentos_maximos}")

        # Solicitud de la dirección hexadecimal o nombre de registro al usuario
        entrada = input("Ingrese la dirección hexadecimal (ej. 0x3B) o nombre: ").strip()

        if entrada.lower() == 'salir':
            print("Sistemas cerrados correctamente. ¡Hasta luego!")
            break

        # Búsqueda dinámica (permitiendo buscar por clave hexadecimal o por nombre de registro)
        resultado = None
        clave_encontrada = None

        # Verificación directa por clave hexadecimal usando .get()
        if entrada in registro_mpu:
            clave_encontrada = entrada
            resultado = registro_mpu.get(entrada)
        else:
            # Búsqueda secundaria por el nombre del registro dentro de los diccionarios anidados
            for k, v in registro_mpu.items():
                if v.get("register_name", "").upper() == entrada.upper():
                    clave_encontrada = k
                    resultado = v
                    break

        # Mostrar especificaciones ordenadamente o manejar errores de forma segura
        if resultado:
            print(f"\n[ÉXITO] Especificaciones para el registro [{clave_encontrada}]:")
            for propiedad, valor in resultado.items():
                print(f"  - {propiedad}: {valor}")
            print("-" * 40 + "\n")
        else:
            print(f"\n[AVISO] El registro '{entrada}' no fue encontrado en la base de datos.\n" + "-" * 40 + "\n")

    else:
        # Se ejecuta si se alcanza el límite del ciclo para control de desbordamiento/seguridad
        print("\n[ALERTA] Se ha alcanzado el número máximo de intentos permitidos por seguridad.")


if __name__ == "__main__":
    consultar_registros()
