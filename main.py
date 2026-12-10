import secrets
import string

def evaluar_fortaleza(longitud, usa_mayus, usa_nums, usa_simbolos):
    """Evalúa la complejidad de la contraseña basada en criterios de seguridad."""
    puntaje = 0
    if longitud >= 12:
        puntaje += 2
    elif longitud >= 8:
        puntaje += 1
        
    if usa_mayus: puntaje += 1
    if usa_nums: puntaje += 1
    if usa_simbolos: puntaje += 1

    if puntaje >= 4:
        return "FUERTE (Resistente a ataques básicos)"
    elif puntaje >= 2:
        return "MEDIA (Aceptable, pero mejorable)"
    else:
        return "DÉBIL (Vulnerable)"

def generar_contrasena():
    print("\n--- CONFIGURACIÓN DE CONTRASEÑA ---")
    
    # Bucle de validación para asegurar entradas numéricas y longitud segura
    while True:
        try:
            longitud = int(input("Ingresa la longitud deseada (mínimo 8 caracteres): "))
            if longitud < 8:
                print("⚠️ Por seguridad, la longitud mínima debe ser de 8 caracteres.")
            elif longitud > 64:
                print("⚠️ El máximo permitido es 64 caracteres.")
            else:
                break
        except ValueError:
            print("❌ Error: Por favor, ingresa un número entero válido.")

    # Estructuras condicionales para construir el conjunto de caracteres (pool)
    caracteres = string.ascii_lowercase  # Minúsculas obligatorias como base
    
    usa_mayus = input("¿Incluir mayúsculas? (s/n): ").lower() == 's'
    usa_nums = input("¿Incluir números? (s/n): ").lower() == 's'
    usa_simbolos = input("¿Incluir símbolos especiales? (s/n): ").lower() == 's'

    if usa_mayus:
        caracteres += string.ascii_uppercase
    if usa_nums:
        caracteres += string.digits
    if usa_simbolos:
        caracteres += string.punctuation

    # Bucle repetitivo para construir la contraseña carácter por carácter
    contrasena = ""
    for _ in range(longitud):
        # secrets.choice garantiza aleatoriedad criptográficamente segura
        contrasena += secrets.choice(caracteres)

    nivel = evaluar_fortaleza(longitud, usa_mayus, usa_nums, usa_simbolos)
    
    print("\n" + "="*40)
    print(f"🔐 Contraseña generada: {contrasena}")
    print(f"🛡️ Nivel de seguridad:  {nivel}")
    print("="*40)

def menu_principal():
    # Bucle principal que mantiene activo el programa hasta que el usuario salga
    while True:
        print("\n=== GENERADOR DE CONTRASEÑAS SEGURAS ===")
        print("1. Generar nueva contraseña")
        print("2. Salir")
        
        opcion = input("Selecciona una opción: ")
        
        if opcion == "1":
            generar_contrasena()
        elif opcion == "2":
            print("Saliendo del sistema. ¡Mantén tus cuentas seguras!")
            break
        else:
            print("❌ Opción no válida. Intenta nuevamente.")

# Punto de entrada del programa
if __name__ == "__main__":
    menu_principal()
