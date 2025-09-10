import re

# Expresiones regulares
estudiante = r"^202[0-9]-[0-9]{5}$"
curso = r"^[A-Z]{3}[0-9]{3}$"

# abrir archivo
archivo = open(r"C:\Users\ACER1\Desktop\COMPILADORES\programa.txt", "r")
lineas = archivo.readlines()
archivo.close()

#analisi lexico y sintactico 
for linea in lineas:
    linea = linea.strip()
    if linea == "" or linea.startswith("#"):
        continue

    tokens = linea.split()
    

    if tokens[0] == "INSERT" and tokens[1] == "estudiante":
        codigo = tokens[3].replace(";", "")
        if re.match(estudiante, codigo):
            print("Instruccion valida: ejecutada")
        else:
            print(f"Error: codigo de estudiante inválido ({codigo})")

    elif tokens[0] == "INSERT" and tokens[1] == "curso":
        codigo = tokens[3].replace(";", "")
        if re.match(curso, codigo):
            print("Instruccion valida: ejecutada")
        else:
            print(f"Error: código de curso inválido ({codigo})")

    elif tokens[0] == "SHOW" and tokens[1] == "estudiante":
        print("Instruccion valida: ejecutada")

    elif tokens[0] == "SHOW" and tokens[1] == "curso":
        codigo = tokens[2].replace(";", "")
        if re.match(curso, codigo):
            print("Instruccion valida: ejecutada")
        else:
            print(f"Error: código de curso invalido ({codigo})")

    else:
        print("Error: instruccion no reconocida")
