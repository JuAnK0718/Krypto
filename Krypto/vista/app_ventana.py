import tkinter as tk
import tkinter.font as tkfont
from tkinter import messagebox

from modelo.lista_enlazada import ListaEnlazada
from vista.componentes import (
    BotonNeon, TarjetaTarea, VisualizadorCadena,
    NEGRO, NEGRO2, NEGRO3, PANEL, BORDE,
    NEON_AZUL, NEON_VERDE, NEON_ROSA, NEON_AMA,
    GRIS, GRIS2, BLANCO, BLANCO2
)


class AppVentana(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ZENVIO  //  Lista Enlazada de Tareas")
        self.geometry("920x750")
        self.minsize(760, 620)
        self.configure(bg=NEGRO)
        self._centrar()

        self.lista = ListaEnlazada()
        self._demo()
        self._build_ui()
        self._refrescar()

    def _centrar(self):
        self.update_idletasks()
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"920x750+{(sw-920)//2}+{(sh-750)//2}")

    def _demo(self):
        self.lista.agregar("Estudiar nodos y punteros", "Cap. 5 del libro de estructuras", "Alta")
        self.lista.agregar("Implementar inserción al final", "Método agregar() en ListaEnlazada", "Alta")
        self.lista.agregar("Diseñar diagrama de la lista", "", "Media")
        self.lista.agregar("Revisar apuntes de clase", "Semana 3", "Baja")

    def _build_ui(self):
        self._build_header()
        self._build_visualizador()

        contenido = tk.Frame(self, bg=NEGRO)
        contenido.pack(fill="both", expand=True, padx=18, pady=8)

        self._build_formulario(contenido)
        tk.Frame(contenido, bg=BORDE, width=1).pack(side="left", fill="y", padx=10)
        self._build_lista(contenido)
        self._build_statusbar()

    def _build_header(self):
        header = tk.Frame(self, bg=NEGRO2)
        header.pack(fill="x")
        tk.Frame(header, bg=NEON_AZUL, height=2).pack(fill="x")

        inner = tk.Frame(header, bg=NEGRO2, padx=20, pady=12)
        inner.pack(fill="x")

        logo_frame = tk.Frame(inner, bg=NEGRO2)
        logo_frame.pack(side="left")

        logo_c = tk.Canvas(logo_frame, width=48, height=48, bg=NEGRO2, highlightthickness=0)
        logo_c.pack(side="left", padx=(0, 14))
        logo_c.create_rectangle(2, 2, 46, 46, outline=NEON_AZUL, width=1)
        logo_c.create_line(8, 10, 40, 10, fill=NEON_AZUL, width=2)
        logo_c.create_line(40, 10, 8, 38, fill=NEON_AZUL, width=2)
        logo_c.create_line(8, 38, 40, 38, fill=NEON_AZUL, width=2)

        txt = tk.Frame(logo_frame, bg=NEGRO2)
        txt.pack(side="left")
        tk.Label(txt, text="ZENVIO", bg=NEGRO2, fg=NEON_AZUL,
                 font=tkfont.Font(family="Consolas", size=22, weight="bold")).pack(anchor="w")
        tk.Label(txt, text="//  gestión de tareas · lista enlazada simple",
                 bg=NEGRO2, fg=GRIS2,
                 font=tkfont.Font(family="Consolas", size=9)).pack(anchor="w")

        self.stats_frame = tk.Frame(inner, bg=NEGRO2)
        self.stats_frame.pack(side="right")

    def _refrescar_stats(self):
        for w in self.stats_frame.winfo_children():
            w.destroy()
        st = self.lista.stats()
        for lbl, val, col in [("TOTAL", st["total"], NEON_AZUL),
                               ("PENDIENTES", st["pendientes"], NEON_AMA),
                               ("COMPLETADAS", st["completadas"], NEON_VERDE)]:
            chip = tk.Frame(self.stats_frame, bg=NEGRO3, padx=12, pady=6)
            chip.pack(side="left", padx=4)
            tk.Label(chip, text=str(val), bg=NEGRO3, fg=col,
                     font=tkfont.Font(family="Consolas", size=18, weight="bold")).pack()
            tk.Label(chip, text=lbl, bg=NEGRO3, fg=GRIS2,
                     font=tkfont.Font(family="Consolas", size=7)).pack()

    def _build_visualizador(self):
        outer = tk.Frame(self, bg=NEGRO2)
        outer.pack(fill="x", padx=18, pady=(8, 4))
        tk.Label(outer, text="ESTRUCTURA  //  cabeza → nodos → NULL",
                 bg=NEGRO2, fg=GRIS,
                 font=tkfont.Font(family="Consolas", size=8)).pack(anchor="w", padx=10, pady=(6, 2))
        self.viz = VisualizadorCadena(outer)
        self.viz.pack(fill="x", padx=8, pady=(0, 8))

    def _build_formulario(self, parent):
        col = tk.Frame(parent, bg=NEGRO, width=280)
        col.pack(side="left", fill="y")
        col.pack_propagate(False)

        tk.Label(col, text="//  NUEVA TAREA", bg=NEGRO, fg=NEON_AZUL,
                 font=tkfont.Font(family="Consolas", size=10, weight="bold")).pack(anchor="w", pady=(6, 10))

        def lbl(t):
            tk.Label(col, text=t, bg=NEGRO, fg=GRIS2,
                     font=tkfont.Font(family="Consolas", size=8)).pack(anchor="w")

        lbl("TÍTULO *")
        self.ent_titulo = self._entry(col)
        self.ent_titulo.pack(fill="x", pady=(2, 10), ipady=4)
        self.ent_titulo.bind("<Return>", lambda e: self._agregar())

        lbl("DESCRIPCIÓN")
        self.ent_desc = tk.Text(col, height=3, bg=NEGRO3, fg=BLANCO,
                                insertbackground=NEON_AZUL, font=("Consolas", 9),
                                relief="flat", bd=0, padx=8, pady=6,
                                highlightthickness=1, highlightbackground=BORDE,
                                highlightcolor=NEON_AZUL)
        self.ent_desc.pack(fill="x", pady=(2, 10))

        lbl("PRIORIDAD")
        self.var_prio = tk.StringVar(value="Media")
        pf = tk.Frame(col, bg=NEGRO)
        pf.pack(fill="x", pady=(2, 14))
        for p, c in [("Alta", NEON_ROSA), ("Media", NEON_AMA), ("Baja", NEON_VERDE)]:
            tk.Radiobutton(pf, text=p, variable=self.var_prio, value=p,
                           bg=NEGRO, fg=c, selectcolor=NEGRO3,
                           activebackground=NEGRO, activeforeground=c,
                           font=("Consolas", 9, "bold")).pack(side="left", padx=(0, 10))

        BotonNeon(col, texto="  [ AGREGAR NODO ]  ", color_neon=NEON_AZUL,
                  ancho=240, alto=36, comando=self._agregar).pack(pady=(4, 20))

        tk.Frame(col, bg=BORDE, height=1).pack(fill="x", pady=4)

        tk.Label(col, text="//  ESTRUCTURA", bg=NEGRO, fg=GRIS,
                 font=("Consolas", 8)).pack(anchor="w", pady=(10, 4))
        self.lbl_struct = tk.Label(col, text="", bg=NEGRO, fg=NEON_VERDE,
                                   font=("Consolas", 8), anchor="w",
                                   wraplength=240, justify="left")
        self.lbl_struct.pack(anchor="w", fill="x")

    def _entry(self, parent):
        return tk.Entry(parent, bg=NEGRO3, fg=BLANCO,
                        insertbackground=NEON_AZUL, font=("Consolas", 10),
                        relief="flat", bd=0, highlightthickness=1,
                        highlightbackground=BORDE, highlightcolor=NEON_AZUL)

    def _build_lista(self, parent):
        col = tk.Frame(parent, bg=NEGRO)
        col.pack(side="left", fill="both", expand=True)

        tk.Label(col, text="//  LISTA DE TAREAS", bg=NEGRO, fg=NEON_AZUL,
                 font=("Consolas", 10, "bold")).pack(anchor="w", pady=(6, 10))

        cf = tk.Frame(col, bg=NEGRO)
        cf.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(cf, bg=NEGRO, highlightthickness=0)
        sb = tk.Scrollbar(cf, orient="vertical", command=self.canvas.yview,
                          bg=NEGRO2, troughcolor=NEGRO2, activebackground=NEON_AZUL)
        self.canvas.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.scroll_frame = tk.Frame(self.canvas, bg=NEGRO)
        self._win_id = self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")

        self.scroll_frame.bind("<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>",
            lambda e: self.canvas.itemconfig(self._win_id, width=e.width))
        self.canvas.bind("<MouseWheel>",
            lambda e: self.canvas.yview_scroll(int(-1 * e.delta / 120), "units"))

    def _build_statusbar(self):
        sb = tk.Frame(self, bg=NEGRO2)
        sb.pack(fill="x", side="bottom")
        tk.Frame(sb, bg=BORDE, height=1).pack(fill="x")
        inner = tk.Frame(sb, bg=NEGRO2, padx=16)
        inner.pack(fill="x")
        tk.Label(inner, text="ZENVIO v1.0  ·  Python + Tkinter  ·  Lista Enlazada Simple",
                 bg=NEGRO2, fg=GRIS, font=("Consolas", 8)).pack(side="left", pady=4)
        self.lbl_status = tk.Label(inner, text="", bg=NEGRO2, fg=NEON_VERDE,
                                   font=("Consolas", 8))
        self.lbl_status.pack(side="right", pady=4)

    def _set_status(self, msg: str, color=NEON_VERDE):
        self.lbl_status.config(text=msg, fg=color)
        self.after(3000, lambda: self.lbl_status.config(text=""))

    def _refrescar(self):
        for w in self.scroll_frame.winfo_children():
            w.destroy()

        nodos = self.lista.recorrer()

        if not nodos:
            tk.Label(self.scroll_frame,
                     text="\n\n    — sin tareas —\n    agrega el primer nodo →\n",
                     bg=NEGRO, fg=GRIS, font=("Consolas", 10)).pack(pady=40)
        else:
            for nodo in nodos:
                TarjetaTarea(self.scroll_frame, nodo,
                             on_completar=self._completar,
                             on_eliminar=self._eliminar
                             ).pack(fill="x", pady=(0, 6), padx=2)

                if nodo.siguiente:
                    f = tk.Frame(self.scroll_frame, bg=NEGRO)
                    f.pack(fill="x", padx=18)
                    tk.Label(f, text=f"  └─▶  siguiente → #{nodo.siguiente.id_nodo}",
                             bg=NEGRO, fg=GRIS,
                             font=("Consolas", 8)).pack(anchor="w")
                    tk.Frame(f, bg=BORDE, height=1).pack(fill="x", pady=3)

        self.viz.actualizar(nodos)
        self._refrescar_stats()
        self.lbl_struct.config(text=repr(self.lista))

    def _agregar(self):
        titulo = self.ent_titulo.get().strip()
        if not titulo:
            self._set_status("⚠ El título es obligatorio.", NEON_ROSA)
            self.ent_titulo.focus_set()
            return
        desc  = self.ent_desc.get("1.0", "end-1c").strip()
        prio  = self.var_prio.get()
        nuevo = self.lista.agregar(titulo, desc, prio)

        self.ent_titulo.delete(0, "end")
        self.ent_desc.delete("1.0", "end")
        self.var_prio.set("Media")

        self._refrescar()
        self._set_status(f"✓ Nodo #{nuevo.id_nodo} agregado.")
        self.after(60, lambda: self.canvas.yview_moveto(1.0))

    def _eliminar(self, id_nodo: int):
        if messagebox.askyesno("Zenvio", f"¿Eliminar el nodo #{id_nodo}?", icon="warning"):
            self.lista.eliminar(id_nodo)
            self._refrescar()
            self._set_status(f"✕ Nodo #{id_nodo} eliminado.", NEON_ROSA)

    def _completar(self, id_nodo: int):
        nodo = self.lista.toggle_completada(id_nodo)
        if nodo:
            self._refrescar()
            self._set_status(f"✓ Tarea #{id_nodo} {'completada' if nodo.completada else 'reabierta'}.")
