import tkinter as tk
from tkinter import scrolledtext, ttk
from abc import ABC, abstractmethod

# =========================
#   SUBSISTEMAS
# =========================

class Luces:
    def encender(self):
        return "💡 Luces encendidas."

    def atenuar(self):
        return "💡 Luces atenuadas para modo cine."


class Proyector:
    def encender(self):
        return "📽️ Proyector encendido."

    def seleccionar_fuente(self, fuente):
        return f"📺 Proyector usando fuente: {fuente}"


class Sonido:
    def encender(self):
        return "🔊 Sistema de sonido encendido."

    def configurar_surround(self):
        return "🎚️ Sonido configurado en modo surround."

    def ajustar_volumen(self, nivel):
        return f"🔉 Volumen ajustado a: {nivel}"


class ReproductorDVD:
    def encender(self):
        return "💿 Reproductor DVD encendido."

    def reproducir(self, pelicula):
        return f"🎬 Reproduciendo película: {pelicula}"


# =========================
#   INTERFAZ FACADE
# =========================

class IHomeTheaterFacade(ABC):
    """
    Interfaz que define el contrato de la fachada.
    El cliente (la UI) trabaja contra esta interfaz,
    no contra implementaciones concretas.
    """

    @abstractmethod
    def ver_pelicula(self, pelicula: str) -> str:
        pass

    @abstractmethod
    def finalizar_pelicula(self) -> str:
        pass


# =========================
#   FACADE ESTÁNDAR
# =========================

class HomeTheaterFacade(IHomeTheaterFacade):
    """
    Implementación estándar del patrón Facade.
    Coordina los subsistemas para simplificar el uso.
    """

    def __init__(self):
        self.luces = Luces()
        self.proyector = Proyector()
        self.sonido = Sonido()
        self.dvd = ReproductorDVD()

    def ver_pelicula(self, pelicula: str) -> str:
        acciones = [
            "\n🎥 Preparando todo para ver una película (Estándar)...\n",
            self.luces.encender(),
            self.luces.atenuar(),
            self.proyector.encender(),
            self.proyector.seleccionar_fuente("DVD"),
            self.sonido.encender(),
            self.sonido.configurar_surround(),
            self.sonido.ajustar_volumen(20),
            self.dvd.encender(),
            self.dvd.reproducir(pelicula),
            "\n🍿 Todo listo. ¡Disfruta tu película!\n"
        ]
        return "\n".join(acciones)

    def finalizar_pelicula(self) -> str:
        acciones = [
            "\n🎬 Finalizando sesión de cine (Estándar)...",
            "🔌 Apagando sistemas básicos.",
            ""
        ]
        return "\n".join(acciones)


# =========================
#   FACADE PREMIUM
# =========================

class HomeTheaterPremium(IHomeTheaterFacade):
    """
    Implementación extendida que demuestra cómo,
    gracias a la interfaz, se puede cambiar la fachada
    sin romper el cliente.
    """

    def __init__(self):
        self.luces = Luces()
        self.proyector = Proyector()
        self.sonido = Sonido()
        self.dvd = ReproductorDVD()

    def ver_pelicula(self, pelicula: str) -> str:
        acciones = [
            "\n🎥 Preparando todo para ver una película (Premium)...\n",
            self.luces.encender(),
            "✨ Activando luces LED ambiente.",
            self.luces.atenuar(),
            self.proyector.encender(),
            self.proyector.seleccionar_fuente("Ultra HD / Streaming"),
            self.sonido.encender(),
            self.sonido.configurar_surround(),
            self.sonido.ajustar_volumen(25),
            "🔊 Activando subwoofer extra.",
            self.dvd.encender(),
            self.dvd.reproducir(pelicula),
            "\n🍿 Todo listo en modo Premium. ¡Disfruta tu experiencia cinematográfica!\n"
        ]
        return "\n".join(acciones)

    def finalizar_pelicula(self) -> str:
        acciones = [
            "\n🎬 Finalizando sesión de cine (Premium)...",
            "🌙 Luces en modo suave.",
            "🔌 Apagando todos los sistemas avanzados.",
            ""
        ]
        return "\n".join(acciones)


# =========================
#   INTERFAZ GRÁFICA (CLIENTE)
# =========================

class App:
    """
    La interfaz gráfica actúa como CLIENTE.
    Solo conoce IHomeTheaterFacade, no los detalles internos.
    """

    def __init__(self, root):
        root.title("🎞️ Sistema de Cine en Casa - Patrón Facade")
        root.geometry("700x450")
        root.config(bg="#181818")

        # Instancias de fachadas
        self.facade_estandar = HomeTheaterFacade()
        self.facade_premium = HomeTheaterPremium()
        # Por defecto usa la estándar
        self.facade: IHomeTheaterFacade = self.facade_estandar

        # Título
        title = tk.Label(
            root,
            text="Patrón Facade - Home Theater",
            font=("Segoe UI", 18, "bold"),
            fg="#FFFFFF",
            bg="#181818"
        )
        title.pack(pady=10)

        # Selector de implementación
        selector_frame = tk.Frame(root, bg="#181818")
        selector_frame.pack(pady=5)

        tk.Label(
            selector_frame,
            text="Implementación de fachada:",
            font=("Segoe UI", 10),
            fg="#CCCCCC",
            bg="#181818"
        ).pack(side=tk.LEFT, padx=5)

        self.impl_var = tk.StringVar(value="Estándar")
        combo = ttk.Combobox(
            selector_frame,
            textvariable=self.impl_var,
            values=["Estándar", "Premium"],
            state="readonly",
            width=12
        )
        combo.pack(side=tk.LEFT)
        combo.bind("<<ComboboxSelected>>", self.cambiar_implementacion)

        # Cuadro de salida
        self.output = scrolledtext.ScrolledText(
            root,
            width=80,
            height=16,
            bg="#101010",
            fg="#00FF88",
            font=("Consolas", 10),
            borderwidth=0
        )
        self.output.pack(pady=10, padx=15)

        # Frame de botones
        button_frame = tk.Frame(root, bg="#181818")
        button_frame.pack(pady=5)

        ver_btn = tk.Button(
            button_frame,
            text="▶ Ver película",
            command=self.ver_pelicula,
            bg="#00FF88",
            fg="#000000",
            font=("Segoe UI", 11, "bold"),
            width=16,
            relief="flat"
        )
        ver_btn.grid(row=0, column=0, padx=8)

        fin_btn = tk.Button(
            button_frame,
            text="⏹ Finalizar sesión",
            command=self.finalizar,
            bg="#FF5555",
            fg="#FFFFFF",
            font=("Segoe UI", 11, "bold"),
            width=16,
            relief="flat"
        )
        fin_btn.grid(row=0, column=1, padx=8)

    # Cambiar entre fachada estándar y premium
    def cambiar_implementacion(self, event=None):
        seleccion = self.impl_var.get()
        if seleccion == "Premium":
            self.facade = self.facade_premium
            self.output.insert(
                tk.END,
                "\n🔁 Cambiada implementación a: HomeTheaterPremium\n"
            )
        else:
            self.facade = self.facade_estandar
            self.output.insert(
                tk.END,
                "\n🔁 Cambiada implementación a: HomeTheaterFacade (Estándar)\n"
            )
        self.output.see(tk.END)

    def ver_pelicula(self):
        pelicula = "Avengers: Endgame"
        mensaje = self.facade.ver_pelicula(pelicula)
        self.output.insert(tk.END, mensaje + "\n")
        self.output.see(tk.END)

    def finalizar(self):
        mensaje = self.facade.finalizar_pelicula()
        self.output.insert(tk.END, mensaje + "\n")
        self.output.see(tk.END)


# =========================
#   PUNTO DE ENTRADA
# =========================

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
