import tkinter as tk
import tkinter.font as tkfont


NEGRO      = "#080B14"
NEGRO2     = "#0E1220"
NEGRO3     = "#141928"
PANEL      = "#111827"
BORDE      = "#1F2A40"
BORDE2     = "#2A3A55"
NEON_AZUL  = "#00D4FF"
NEON_VERDE = "#00FF9C"
NEON_ROSA  = "#FF2D78"
NEON_AMA   = "#FFD700"
GRIS       = "#3A4560"
GRIS2      = "#6B7A99"
BLANCO     = "#E8F0FF"
BLANCO2    = "#C5CDE6"

PRIO_NEON  = {"Alta": NEON_ROSA, "Media": NEON_AMA, "Baja": NEON_VERDE}

# colores de fondo semitransparente simulados (Tkinter no soporta alpha)
PRIO_BG = {"Alta": "#2A0A14", "Media": "#2A2200", "Baja": "#002A18"}
BTN_BG  = {"Alta": "#1A0008", "Media": "#1A1600", "Baja": "#001A10"}


class BotonNeon(tk.Canvas):
    def __init__(self, parent, texto: str, color_neon: str = NEON_AZUL,
                 comando=None, ancho=160, alto=38, **kwargs):
        super().__init__(parent, width=ancho, height=alto,
                         bg=NEGRO2, highlightthickness=0, **kwargs)
        self._texto  = texto
        self._color  = color_neon
        self._cmd    = comando
        self._ancho  = ancho
        self._alto   = alto

        self._dibujar(brillo=False)
        self.bind("<Enter>",    self._on_enter)
        self.bind("<Leave>",    self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _dibujar(self, brillo: bool):
        self.delete("all")
        c = self._color

        if brillo:
            self.create_rectangle(2, 2, self._ancho - 2, self._alto - 2,
                                  fill="#1A1A2E", outline="")

        self.create_rectangle(1, 1, self._ancho - 1, self._alto - 1,
                              fill="", outline=c, width=2 if not brillo else 1)

        L = 8
        for x1, y1, x2, y2 in [
            (1, 1, 1+L, 1), (1, 1, 1, 1+L),
            (self._ancho-1-L, 1, self._ancho-1, 1),
            (self._ancho-1, 1, self._ancho-1, 1+L),
            (1, self._alto-1, 1+L, self._alto-1),
            (1, self._alto-1, 1, self._alto-1-L),
            (self._ancho-1-L, self._alto-1, self._ancho-1, self._alto-1),
            (self._ancho-1, self._alto-1-L, self._ancho-1, self._alto-1),
        ]:
            self.create_line(x1, y1, x2, y2, fill=c, width=2)

        self.create_text(self._ancho // 2, self._alto // 2,
                         text=self._texto, fill=BLANCO if brillo else BLANCO2,
                         font=tkfont.Font(family="Consolas", size=9, weight="bold"))

    def _on_enter(self, e):
        self._dibujar(brillo=True)
        self.config(cursor="hand2")

    def _on_leave(self, e):
        self._dibujar(brillo=False)
        self.config(cursor="")

    def _on_click(self, e):
        if self._cmd:
            self._cmd()


class TarjetaTarea(tk.Frame):
    def __init__(self, parent, nodo, on_completar, on_eliminar, **kwargs):
        alpha_bg = NEGRO3 if not nodo.completada else NEGRO2
        super().__init__(parent, bg=alpha_bg, **kwargs)

        color_prio = PRIO_NEON.get(nodo.prioridad, GRIS2)
        prio_bg    = PRIO_BG.get(nodo.prioridad, NEGRO3)

        tk.Frame(self, bg=color_prio, width=4).pack(side="left", fill="y")

        cuerpo = tk.Frame(self, bg=alpha_bg, padx=12, pady=8)
        cuerpo.pack(side="left", fill="both", expand=True)

        fila1 = tk.Frame(cuerpo, bg=alpha_bg)
        fila1.pack(fill="x")

        id_c = tk.Canvas(fila1, width=34, height=20, bg=alpha_bg, highlightthickness=0)
        id_c.pack(side="left", padx=(0, 8))
        id_c.create_rectangle(0, 0, 34, 20, fill=prio_bg, outline=color_prio, width=1)
        id_c.create_text(17, 10, text=f"#{nodo.id_nodo}", fill=color_prio,
                         font=tkfont.Font(family="Consolas", size=8, weight="bold"))

        tk.Label(fila1, text=nodo.titulo, bg=alpha_bg,
                 fg=GRIS2 if nodo.completada else BLANCO,
                 font=tkfont.Font(family="Segoe UI", size=11, weight="bold",
                                  overstrike=nodo.completada),
                 anchor="w").pack(side="left", fill="x", expand=True)

        tk.Label(fila1, text=f" {nodo.prioridad} ",
                 bg=prio_bg, fg=color_prio,
                 font=tkfont.Font(family="Consolas", size=8, weight="bold"),
                 padx=4, pady=1).pack(side="right", padx=4)

        if nodo.descripcion:
            tk.Label(cuerpo, text=nodo.descripcion, bg=alpha_bg, fg=GRIS2,
                     font=tkfont.Font(family="Segoe UI", size=9),
                     anchor="w", wraplength=460).pack(fill="x", pady=(2, 0))

        fila2 = tk.Frame(cuerpo, bg=alpha_bg)
        fila2.pack(fill="x", pady=(6, 0))

        sig_txt = f"-> #{nodo.siguiente.id_nodo}" if nodo.siguiente else "-> NULL"
        tk.Label(fila2,
                 text=f"  {nodo.fecha}   siguiente: {sig_txt}",
                 bg=alpha_bg, fg=GRIS2,
                 font=tkfont.Font(family="Consolas", size=8)).pack(side="left")

        btns = tk.Frame(fila2, bg=alpha_bg)
        btns.pack(side="right")

        txt_c = "Listo" if not nodo.completada else "Reabrir"
        col_c = NEON_VERDE if not nodo.completada else NEON_AMA
        BotonNeon(btns, texto=txt_c, color_neon=col_c, ancho=90, alto=26,
                  comando=lambda n=nodo.id_nodo: on_completar(n)).pack(side="left", padx=(0, 6))
        BotonNeon(btns, texto="Borrar", color_neon=NEON_ROSA, ancho=90, alto=26,
                  comando=lambda n=nodo.id_nodo: on_eliminar(n)).pack(side="left")


class VisualizadorCadena(tk.Canvas):
    RADIO      = 22
    SEPARACION = 90

    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=NEGRO, highlightthickness=0, height=80, **kwargs)
        self._nodos = []

    def actualizar(self, nodos: list):
        self._nodos = nodos
        self._redibujar()
        self.bind("<Configure>", lambda e: self._redibujar())

    def _redibujar(self):
        self.delete("all")
        nodos = self._nodos

        if not nodos:
            self.create_text(self.winfo_width() // 2 or 300, 40,
                             text="-- lista vacia --", fill=GRIS,
                             font=("Consolas", 9))
            return

        R   = self.RADIO
        SEP = self.SEPARACION
        cx0 = max(40, (self.winfo_width() - len(nodos) * (2*R + SEP) - SEP) // 2 + 40)
        cy  = 40

        for i, nodo in enumerate(nodos):
            cx    = cx0 + i * (2*R + SEP)
            color = PRIO_NEON.get(nodo.prioridad, GRIS2)
            fill  = PRIO_BG.get(nodo.prioridad, NEGRO3) if not nodo.completada else GRIS

            self.create_oval(cx-R, cy-R, cx+R, cy+R, outline=color, fill=fill, width=2)

            if nodo.completada:
                self.create_text(cx, cy, text="OK", fill=NEON_VERDE,
                                 font=("Consolas", 8, "bold"))
            else:
                self.create_text(cx, cy-6, text=f"#{nodo.id_nodo}", fill=color,
                                 font=("Consolas", 8, "bold"))
                titulo_c = nodo.titulo[:8] + ("..." if len(nodo.titulo) > 8 else "")
                self.create_text(cx, cy+8, text=titulo_c, fill=BLANCO2,
                                 font=("Consolas", 7))

            if nodo.siguiente:
                self._flecha(cx+R, cy, cx+2*R+SEP-R, cy, color)

        ux = cx0 + len(nodos) * (2*R + SEP)
        self.create_text(ux, cy, text="NULL", fill=NEON_ROSA,
                         font=("Consolas", 9, "bold"))
        self._flecha(cx0 + (len(nodos)-1) * (2*R+SEP) + R, cy, ux-26, cy, NEON_ROSA)

    def _flecha(self, x1, y, x2, y2, color):
        self.create_line(x1, y, x2, y2, fill=color, width=1,
                         arrow="last", arrowshape=(8, 10, 3))
