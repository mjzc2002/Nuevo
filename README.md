# Software de Gestión de Datos y Combate - Entorno Pokémon 🎮

¡Bienvenido! Este es un proyecto de desarrollo propio enfocado en el entorno competitivo de Pokémon. Está diseñado utilizando programación orientada a objetos (POO) en Python, con el objetivo de gestionar información detallada de los Pokémon, administrar equipos competitivos y simular las mecánicas de un combate real.

Este software refleja mi capacidad para modelar problemas del mundo real a través de la lógica de código, manejar estructuras de datos dinámicas y aplicar fundamentos avanzados de programación.

## 🚀 Características Principales

- **Gestión Completa de Pokémon (POO):** Creación y modelado de Pokémon como objetos, controlando sus atributos clave como nombre, vida actual, vida máxima, estadísticas y estados.
- **Lógica de Combate y Daño:** Sistema automatizado para procesar el daño recibido por los Pokémon en batalla, actualizando sus puntos de salud (PS) en tiempo real y gestionando el estado de "debilitado" cuando la vida llega a cero.
- **Sistema Inteligente de Curación:** Implementación de un algoritmo de recuperación que permite sanar a los Pokémon de forma dinámica (por ejemplo, mediante pociones), asegurando mediante lógica condicional que la vida recuperada nunca sobrepase los puntos de salud máximos permitidos del Pokémon.
- **Almacenamiento de Datos:** Estructuración de la información y persistencia de datos de los equipos competitivos.

## 🛠️ Tecnologías y Conceptos Aplicados

- **Lenguaje principal:** Python 3
- **Paradigma:** Programación Orientada a Objetos (POO) mediante el uso de clases, métodos (`self`) e instanciación.
- **Estructuras de Control:** Lógica algorítmica basada en condicionales complejas (`if/else`), bucles y manejo de flujos de datos.
- **Formatos de Datos:** Uso de JSON para la lectura, actualización limpia y almacenamiento estructurado de la información.

## 📦 Estructura del Código Key

El proyecto cuenta con módulos específicos para cada componente, destacando la lógica algorítmica en funciones de estado como:

*   **Procesamiento de daño:** Modifica los PS actuales y valida si el Pokémon puede seguir combatiendo.
*   **Método de curación:**
```python
    def curacion_pokemon(self, cantidad):
        # Aumenta la vida con la cantidad recibida
        self.vida = self.vida + cantidad 
        # Valida que la sanación no supere el límite máximo
        if self.vida > self.vida_maxima: 
            self.vida = self.vida_maxima
    ```

## 👨‍💻 Autor

- **Matías Andrés Jiménez Calfunao**
- Estudiante de Analista Programador (INACAP)
- GitHub: [github.com/mjzc2002](https://github.com/mjzc2002)
