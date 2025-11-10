# 🎬 Patrón de Diseño Facade — Sistema de Cine en Casa

## 🧩 Descripción del problema

Imagina un **sistema de cine en casa** donde el usuario debe encender manualmente cada uno de sus componentes: las luces, el proyector, el sistema de sonido y el reproductor de DVD.  
Cada uno de estos subsistemas tiene su propio conjunto de métodos y configuraciones.  

Esto genera los siguientes **problemas**:

- El usuario debe conocer cómo funciona cada parte interna del sistema.  
- El código cliente termina con muchas dependencias y llamadas repetitivas.  
- Cualquier cambio en un subsistema podría afectar todo el sistema.  
- La experiencia de uso se vuelve compleja y difícil de mantener.

---

## 💡 Solución: Patrón de Diseño *Facade*

Para resolver este problema se implementa el **patrón estructural Facade**, el cual **proporciona una interfaz unificada y simple** que agrupa la funcionalidad de varios subsistemas complejos.

En lugar de interactuar directamente con las clases `Luces`, `Proyector`, `Sonido` y `ReproductorDVD`, se crea una clase `HomeTheaterFacade` que actúa como **fachada** del sistema, encargándose de coordinar todos los componentes internos.

Además, se implementa una **interfaz (`IHomeTheaterFacade`)** que define los métodos que toda fachada debe cumplir.  
Esto permite crear nuevas versiones del sistema como `HomeTheaterPremium`, sin alterar el código existente.

---

## ⚙️ Justificación del uso del patrón

El patrón **Facade** se utiliza en este proyecto porque:

1. **Reduce la complejidad**: el cliente (usuario o interfaz gráfica) solo necesita conocer una clase (`HomeTheaterFacade`), en lugar de múltiples subsistemas.  
2. **Desacopla el sistema**: los cambios internos en las clases `Luces`, `Sonido` o `Proyector` no afectan al cliente.  
3. **Mejora la mantenibilidad**: permite agregar o reemplazar componentes sin modificar el código externo.  
4. **Permite extensibilidad**: al implementar una interfaz (`IHomeTheaterFacade`), se pueden crear diferentes versiones de la fachada, como `HomeTheaterPremium`, sin alterar el código existente.  

---

## 🧠 Estructura del diseño

El sistema sigue esta arquitectura:

```
Cliente (interfaz gráfica)
        │
        ▼
 IHomeTheaterFacade  ←──  HomeTheaterFacade / HomeTheaterPremium
        │
        ▼
   Luces, Proyector, Sonido, ReproductorDVD
```

- **Cliente:** Interfaz Tkinter (representa al usuario).  
- **IHomeTheaterFacade:** Interfaz que define el contrato de la fachada.  
- **HomeTheaterFacade:** Implementación base del patrón Facade.  
- **HomeTheaterPremium:** Versión extendida con más funciones.  
- **Subsistemas:** Clases que realizan las tareas reales del sistema.  

---

## 💻 Ejecución del programa

El programa incluye una **interfaz gráfica (Tkinter)** donde el usuario puede:
- Presionar el botón **“Ver película”** para iniciar todos los sistemas.  
- Presionar **“Finalizar sesión”** para apagarlos.

### Requisitos:
- Python 3.8 o superior (Tkinter viene preinstalado)

### Ejecución:
```bash
python main.py
```

---

## 🧩 Beneficios obtenidos

- Simplificación del uso del sistema por parte del cliente.  
- Código más limpio, ordenado y fácil de mantener.  
- Posibilidad de escalar el sistema (por ejemplo, agregar control por voz o funciones premium).  
- Cumple con el principio **Abierto/Cerrado** (Open/Closed Principle) de la programación orientada a objetos.

---

## 📚 Conclusión

El **patrón Facade** permitió resolver el problema de complejidad del sistema al proporcionar un punto de acceso único que oculta los detalles internos.  
De esta forma, el cliente puede interactuar con el sistema de manera simple y clara, sin preocuparse por cómo se coordinan los subsistemas.

Este diseño no solo mejora la experiencia del usuario, sino que también **facilita la extensibilidad y el mantenimiento** del software, demostrando el poder de aplicar patrones de diseño correctamente.
