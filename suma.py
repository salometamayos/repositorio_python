def fun(x,y):
    z = x+y
    return z

x = int(input("ingrese el primer numero"))
y = int(input("ingrese el segundo numero"))
resultado = f"la suma es igual a: {fun(x, y)}"
print(resultado)
with open("resultado.txt", "w") as archivo:
    archivo.write(resultado)