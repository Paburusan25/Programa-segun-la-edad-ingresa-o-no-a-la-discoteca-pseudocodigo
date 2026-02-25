#Paso 1 : solicitar al usuario que ingrese la edad del cliente

edad = int(input("Ingrese la edad: "))

#Paso 2 : Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca


pemitido = True if edad >= 18 else False


#Paso 3 : Mostrar al ususrio si su cliente puede o no ingresar a la discoteca
if pemitido:
    print("permitido")
else :
    print("No permitido")


 