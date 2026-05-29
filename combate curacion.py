class Pokemon:
    # 1. El Constructor: Aquí definimos qué necesita el Pokémon al nacer
    def __init__(self, nombre_pokemon, tipo, vida_maxima):
        self.nombre = nombre_pokemon  # Atributo
        self.tipo = tipo              # Atributo
        self.vida = vida_maxima        # Atributo (irá cambiando)
        self.vida_maxima = vida_maxima # Atributo (el tope de su vida)

    # 2. El Método: Una acción que el Pokémon sabe hacer
    def recibir_daño(self, cantidad):
        self.vida = self.vida - cantidad
        
        # Validación para que la vida no baje de 0
        if self.vida < 0:
            self.vida = 0
        print(f"💥 ¡{self.nombre} recibió {cantidad} de daño!")
        print(f"📊 Vida restante: {self.vida}/{self.vida_maxima}\n")
        if self.vida == 0:
            print(f"💀 ¡{self.nombre} se ha debilitado!\n")
    ##LO AGREGADO POR MI A ESTE CODIGO
    def curacion_pokemon (self, cantidad):#creamos la funcion de curacion que va atener dos atributos que es self y cantidad
        self.vida = self.vida + cantidad #aumentamos la vida del pokemon con la cantidad que se le va a curar
        if self.vida > self.vida_maxima: #verificamos que la snacion no sobrepase la vida maxima del pokemon
            self.vida = self.vida_maxima #si la vida del pokemon es mayor a la vida maxima osea que snaria mas de lo que puede tener entonces en ves de agregar mas valor solo quedaria con la vida maixma a tope que por logica si un pokmeon tine 150 de ps y le quedan 50 y se tira la pocion de 200 ps de curacion el pokemon se sans por completo, no se le agrega mas vida por la snacion restante 
        if self.vida == self.vida_maxima: ## si la vida actual que es self.vida es igual a la vida maxima despues de curar al pokemon entonces se impirmira el mensaje de que se ha curado completamente
            print(f"{self.vida} / {self.vida_maxima} / {self.nombre} se ha curado completamente")## mostramos el mensaje de que el pokemon se ha curadop por completo usando la logica de juegos pokemon mostrabdi kla vida actual self.vida y la vida maxima self.vida maxima y el nombre ducuendo que se ha curado por completo 
        else: ## en caso de que no lo sane por comlleto mostrara lo mismo pero solo dicinendo que lo sanmo yu mostrando la canmtidad de ps quie se le ha curado al pokemon 
            print(f"{self.vida} / {self.vida_maxima} / {self.nombre} ha sido curado por {cantidad}PS")


# =====================================================================
# 3. Creación de Objetos Reales
# =====================================================================

# Creamos dos objetos independientes usando el mismo molde
mi_pokemon = Pokemon("Politoed", "Agua", 190)
rival_pokemon = Pokemon("Gengar", "Fantasma", 135)

# Probemos la interacción en la terminal
print(f"--- ¡Inicio del Combate! ---")
print(f"Tu Pokémon: {mi_pokemon.nombre} | Rival: {rival_pokemon.nombre}\n")

# ¡El rival nos ataca!
mi_pokemon.recibir_daño(50) 

# ¡Ahora es nuestro turno de curarnos!
print("\n---- Has usado una pocion normal ----")

mi_pokemon.curacion_pokemon(30) ##curamso a nuestro politoed con una pocin normal 