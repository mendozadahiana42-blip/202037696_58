# Escenario 5 - Gestión de Voltaje en Banco de Baterías de Nodo UNAD
# Desarrollado : Camilo Lozano
chequeo_baterias = True
voltios = 24.0
muestra = 0
max_muestras = 20

while chequeo_baterias and muestra < max_muestras:
    muestra += 1
    print(f"muestra {muestra}: {voltios:.1f} V")

    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Circuito abierto")
        chequeo_baterias = False
    elif voltios > 27.5:
        print("Protección: Banco saturado. Disipador térmico activado")
        voltios -= 1.5
    elif voltios >= 21:
        print("Sistema operativo en flotación segura.")
        voltios += 0.2
    else:
        print("Protección: Corte de carga por baja tensión.")
        voltios += 1.0

if muestra >= max_muestras and chequeo_baterias:
    print("Fin del monitoreo: Limite de muestras alcanzado.")
