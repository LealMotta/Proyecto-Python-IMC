# GitHub: https://github.com/LealMotta/Proyecto-Python-IMC

nombre = input("Nombre: ")
edad = int(input("Edad: "))
peso = float(input("Peso: "))
estatura = float(input("Estatura: "))

imc = peso / (estatura ** 2)

print(f"\nHola {nombre}, tienes {edad} años.")
print(f"Tu Índice de Masa Corporal (IMC) es: {imc:.2f}")