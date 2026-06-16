def Celcius_Fahrenheit():
    print("Grados Celcius a Fahrenheit")
    Celcius = float(input("\nIngrese los grados Celcius: "))
    Farenheit = Celcius * 1.8 + 32
    print(f"Grados Celcius a Farenheit {Farenheit}")

def Celcius_Kelvin():
    print("Grados Celcius a Kelvin")
    Celsius = float(input("\nIngrese los grados Celcius: "))
    Kelvin = Celsius + 273.15
    print(f"Grados Celcius a Kelvin {Kelvin}")

def Celsius_Rankine():
    print("Grados Celcius a Rankine")
    Celsius = float(input("\nIngrese los grados Celcius: "))
    Rankine = (Celsius + 273.15) * 1.8
    print(f"Grados Celcius a Rankine {Rankine}")

def Farenheit_Celcius():
    print("Grados Farenheit a Celcius")
    Farenheit = float(input("\nIngrese los grados Farenheit: "))
    Celsius = (Farenheit - 32) / 1.8
    print(f"Grados Farenheit a Celcius {Celsius}")

def Farenheit_Kelvin():
    print("Grados Farenheit a Kelvin")
    Farenheit = float(input("\nIngrese los grados Farenheit: "))
    Kelvin = (Farenheit + 459.67) / 1.8
    print(f"Grados Farenheit a Kelvin {Kelvin}")

def Farenheit_Rankine():
    print("Grados Farenheit a Rankine")
    Farenheit = float(input("\nIngrese los grados Farenheit: "))
    Rankine = Farenheit + 459.67
    print(f"Grados Farenheit a Rankine {Rankine}")

def Kelvin_Celcius():
    print("Grados Kelvin a Celcius")
    Kelvin = float(input("\nIngrese los grados Kelvin: "))
    Celcius = Kelvin - 273.15
    print(f"Grados Kelvin a Celcius {Celcius}")

def Kelvin_Farenheit():
    print("Grados Kelvin a Farenheit")
    Kelvin = float(input("\nIngrese los grados Kelvin: "))
    Farenheit = (Kelvin * 9/5) - 459.67
    print(f"Grados Kelvin a Farenheit {Farenheit}")

def menu_principal():
    while True:
        print("Menu de conversiones")
        print("\nGrados Celcius a Fahrenheit")
        print("Grados Celcius a Kelvin")
        print("Grados Celcius a Rankine")
        print("Grados Farenheit a Celcius")
        print("Grados Farenheit a Kelvin")
        print("Grados Farenheit a Rankine")
        print("Kelvin a Celcius")
        print("Kelvin a Farenheit")

        opcion = input("\nIngrese una opcion: ")
        match opcion:
            case '1':
                Celcius_Fahrenheit()
                break
            case '2':
                Celcius_Kelvin()
                break
            case '3':
                Celsius_Rankine()
                break
            case '4':
                Farenheit_Celcius()
            case '5':
                Farenheit_Kelvin()
                break
            case '6':
                Farenheit_Rankine()
                break
            case '7':
                Kelvin_Celcius()
                break
            case '8':
                Kelvin_Farenheit()
                break
            case '0': break
            case _: print("opcion incorrecta")




menu_principal()