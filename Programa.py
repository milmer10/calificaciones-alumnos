def pedir_calificacion():
    while True:
        try:
            cal = int(input("Ingresa una calificación (1-10): "))
            if 1 <= cal <= 10:
                return cal
            else:
                print("Calificación inválida")
        except:
            print("Error, ingresa un número")