def par_ou_impar(n):
    if n % 2 == 0:
        return "par"
    else:
        return "ímpar"
resultado = par_ou_impar(25)
print("O número 25 é:", resultado)