class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

def buscar(nodo, valor):
    """Busca un nodo por su valor recorriendo todo el árbol."""
    if nodo is None:
        return None
    if nodo.valor == valor:
        return nodo
    encontrado = buscar(nodo.izquierdo, valor)
    if encontrado is not None:
        return encontrado
    return buscar(nodo.derecho, valor)

def imprimir_arbol(nodo, nivel=0, prefijo="Raiz: "):
    if nodo is not None:
        print("    " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierdo, nivel + 1, "Izq: ")
        imprimir_arbol(nodo.derecho, nivel + 1, "Der: ")


raiz = Nodo(int(input("Valor de la raiz: ")))

while True:
    opcion = input("\nAgregar otro nodo? (s/n): ").lower()
    if opcion != "s":
        break

    valor = int(input("Valor del nuevo nodo: "))
    valor_padre = int(input("Valor del nodo padre: "))

    padre = buscar(raiz, valor_padre)
    if padre is None:
        print("No existe un nodo con ese valor. Intenta de nuevo.")
        continue

    lado = input("Hacia donde va? (i = izquierda, d = derecha): ").lower()

    if lado == "i":
        if padre.izquierdo is None:
            padre.izquierdo = Nodo(valor)
            print(f"Nodo {valor} agregado a la izquierda de {valor_padre}")
        else:
            print("Ese lado ya esta ocupado.")
    elif lado == "d":
        if padre.derecho is None:
            padre.derecho = Nodo(valor)
            print(f"Nodo {valor} agregado a la derecha de {valor_padre}")
        else:
            print("Ese lado ya esta ocupado.")
    else:
        print("Opcion invalida, usa 'i' o 'd'.")

print("\nArbol final:")
imprimir_arbol(raiz)