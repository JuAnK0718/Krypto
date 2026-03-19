from modelo.nodo import Nodo


class ListaEnlazada:
    def __init__(self):
        self.cabeza: Nodo | None = None
        self._ultimo_id: int = 0

    def agregar(self, titulo: str, descripcion: str = "",
                prioridad: str = "Media") -> Nodo:
        self._ultimo_id += 1
        nuevo = Nodo(self._ultimo_id, titulo, descripcion, prioridad)

        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo

        return nuevo

    def eliminar(self, id_nodo: int) -> bool:
        if self.cabeza is None:
            return False

        if self.cabeza.id_nodo == id_nodo:
            self.cabeza = self.cabeza.siguiente
            return True

        actual = self.cabeza
        while actual.siguiente:
            if actual.siguiente.id_nodo == id_nodo:
                actual.siguiente = actual.siguiente.siguiente
                return True
            actual = actual.siguiente

        return False

    def toggle_completada(self, id_nodo: int) -> Nodo | None:
        actual = self.cabeza
        while actual:
            if actual.id_nodo == id_nodo:
                actual.completada = not actual.completada
                return actual
            actual = actual.siguiente
        return None

    def recorrer(self) -> list[Nodo]:
        nodos = []
        actual = self.cabeza
        while actual:
            nodos.append(actual)
            actual = actual.siguiente
        return nodos

    def stats(self) -> dict:
        nodos  = self.recorrer()
        total  = len(nodos)
        hechas = sum(1 for n in nodos if n.completada)
        return {"total": total, "completadas": hechas, "pendientes": total - hechas}

    def __repr__(self) -> str:
        partes = [str(n.id_nodo) for n in self.recorrer()]
        return "cabeza → " + " → ".join(partes) + " → NULL"
