import time



def escanear_red():

    print("\n[*] Iniciando escaneo de red...")

    time.sleep(1)

    print("  → Dispositivo encontrado: 192.168.1.1  (Router)")

    print("  → Dispositivo encontrado: 192.168.1.10 (Switch)")

    print("  → Dispositivo encontrado: 192.168.1.20 (Host)")

    print("[✓] Escaneo completado.\n")



def ver_interfaces():

    print("\n[*] Listando interfaces virtuales...")

    time.sleep(1)

    interfaces = [

        {"nombre": "eth0",    "ip": "192.168.1.5",   "estado": "Activa"},

        {"nombre": "eth1",    "ip": "10.0.0.1",      "estado": "Activa"},

        {"nombre": "lo",      "ip": "127.0.0.1",     "estado": "Activa"},

        {"nombre": "vlan100", "ip": "172.16.0.1",    "estado": "Inactiva"},

    ]

    print(f"  {'Interfaz':<10} {'IP':<16} {'Estado'}")

    print("  " + "-" * 36)

    for iface in interfaces:

        print(f"  {iface['nombre']:<10} {iface['ip']:<16} {iface['estado']}")

    print()



def ping_dispositivo():

    host = input("\n  Ingresa la IP del dispositivo a verificar: ").strip()

    print(f"[*] Enviando paquetes a {host}...")

    time.sleep(1)

    print(f"  → Respuesta de {host}: tiempo=12ms TTL=64")

    print(f"  → Respuesta de {host}: tiempo=10ms TTL=64")

    print(f"  → Respuesta de {host}: tiempo=11ms TTL=64")

    print(f"[✓] {host} está activo y responde correctamente.\n")



def mostrar_menu():

    print("=" * 40)

    print("   HERRAMIENTA DE AUTOMATIZACIÓN SDN")

    print("=" * 40)

    print("  1. Escanear red")

    print("  2. Ver interfaces virtuales")

    print("  3. Verificar conectividad (Ping)")

    print("  4. Salir")

    print("=" * 40)



def main():

    while True:

        mostrar_menu()

        opcion = input("  Selecciona una opción: ").strip()



        if opcion == "1":

            escanear_red()

        elif opcion == "2":

            ver_interfaces()

        elif opcion == "3":

            ping_dispositivo()

        elif opcion == "4":

            print("\n[✓] Saliendo del sistema. ¡Hasta pronto!\n")

            break

        else:

            print("\n[!] Opción no válida. I ntenta de nuevo.\n")



if __name__ == "__main__":

    main()
