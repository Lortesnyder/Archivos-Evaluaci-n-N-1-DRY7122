ACL = input("Inserte el numero de la ACL: ")
ACL = int(ACL)
if (ACL >0 and ACL < 100) or (ACL > 1299 and ACL < 2000):
    print("La Lista de acceso es Estandar")
elif (ACL >99 and ACL < 200) or (ACL > 1999 and ACL < 2700):
    print("La Lista de acceso es Extendida")
else:
    print("La ACL ingresada es incorrecta")