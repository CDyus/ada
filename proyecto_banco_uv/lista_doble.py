"""Lista doblemente enlazada de clientes."""


class Nodo:
    def __init__(self, cliente):
        self.cliente = cliente
        self.anterior = None
        self.siguiente = None


class ListaDoble:
    def __init__(self, clientes=()):
        self.cabeza = None
        self.cola = None
        self.tamano = 0
        for cliente in clientes:
            self.insertar(cliente)

    def insertar(self, cliente):
        """Inserta al final en O(1) gracias al puntero a la cola."""
        nuevo = Nodo(cliente)
        if self.cola is None:
            self.cabeza = self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamano += 1

    def buscar(self, documento):
        """Retorna el nodo con ese documento o None. O(n)."""
        actual = self.cabeza
        while actual is not None:
            if actual.cliente["documento"] == documento:
                return actual
            actual = actual.siguiente
        return None

    def eliminar(self, nodo):
        """Desenlaza un nodo ya encontrado. O(1). El permiso se pide en main.py."""
        if nodo.anterior is None:
            self.cabeza = nodo.siguiente
        else:
            nodo.anterior.siguiente = nodo.siguiente
        if nodo.siguiente is None:
            self.cola = nodo.anterior
        else:
            nodo.siguiente.anterior = nodo.anterior
        self.tamano -= 1

    def adelante(self):
        actual = self.cabeza
        while actual is not None:
            yield actual.cliente
            actual = actual.siguiente

    def atras(self):
        actual = self.cola
        while actual is not None:
            yield actual.cliente
            actual = actual.anterior
