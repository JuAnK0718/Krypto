from datetime import datetime


class Nodo:
    def __init__(self, id_nodo: int, titulo: str,
                 descripcion: str = "", prioridad: str = "Media"):
        self.id_nodo     = id_nodo
        self.titulo      = titulo
        self.descripcion = descripcion
        self.prioridad   = prioridad
        self.completada  = False
        self.fecha       = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.siguiente: "Nodo | None" = None  # apunta al siguiente nodo

    def __repr__(self) -> str:
        sig = self.siguiente.id_nodo if self.siguiente else "NULL"
        return f"Nodo(id={self.id_nodo}, titulo='{self.titulo}', siguiente→{sig})"
