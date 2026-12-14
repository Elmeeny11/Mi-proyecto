"""Muestra los números del 1 al 100 divisibles entre 3 y 5."""

INICIO = 1
FIN = 100

def main():
    print(f"Números del {INICIO} al {FIN} divisibles entre 3 y 5:")
    for i in range(INICIO, FIN + 1):
        if i % 3 == 0 and i % 5 == 0:
            print(f"{i}")


if __name__ == "__main__":
    main()
