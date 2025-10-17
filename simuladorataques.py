

password_real = "python2025"
intento = 0
max_intento = 3

while intento < max_intento:
    entrada = input("Introduce la contraseña: ").strip()
    if entrada == password_real:
        print("ACCESO CONCEDIDO")
        break
    else:
        intento += 1
        print(f"Contraseña incorrecta. Intento {intento}/{max_intento}.")
else:
    print("Bloqueo temporal: demasiados intentos.")