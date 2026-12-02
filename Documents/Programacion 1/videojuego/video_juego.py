from abc import ABC, abstractmethod


# 1. Clase Abstracta - Personaje
class Personaje(ABC):
    def __init__(self, nombre: str, vida: int, nivel: int):
        self._nombre = nombre
        self.__vida = max(0, vida)
        self.nivel = nivel

    @property
    def vida(self) -> int:
        """Getter de solo lectura para la vida."""
        return self.__vida

    @abstractmethod
    def atacar(self) -> str:
        pass

    @abstractmethod
    def habilidad_especial(self) -> str:
        pass

    def presentarse(self) -> str:
        return f"Soy {self._nombre}, nivel {self.nivel} y tengo {self.__vida} de vida"

    def recibir_danio(self, cantidad: int) -> str:
        if cantidad < 0:
            cantidad = 0
        self.__vida = max(0, self.__vida - cantidad)
        if self.__vida == 0:
            return f"{self._nombre} ha sido derrotado"
        return f"{self._nombre} recibió {cantidad} de daño. Vida restante: {self.__vida}"


# 2. Herencia
class Guerrero(Personaje):
    def __init__(self, nombre: str, vida: int, nivel: int, fuerza: int):
        super().__init__(nombre, vida, nivel)
        self.fuerza = fuerza

    def atacar(self) -> str:
        return f"{self._nombre} golpea con su espada (Fuerza: {self.fuerza})"

    def habilidad_especial(self) -> str:
        return f"{self._nombre} usa Golpe Sísmico"


class Mago(Personaje):
    def __init__(self, nombre: str, vida: int, nivel: int, mana: int):
        super().__init__(nombre, vida, nivel)
        self.mana = mana

    def atacar(self) -> str:
        return f"{self._nombre} lanza un proyectil mágico (Maná: {self.mana})"

    def habilidad_especial(self) -> str:
        return f"{self._nombre} usa Tormenta Arcana"


class Arquero(Personaje):
    def __init__(self, nombre: str, vida: int, nivel: int, precision: int):
        super().__init__(nombre, vida, nivel)
        self.precision = precision

    def atacar(self) -> str:
        return f"{self._nombre} dispara una flecha (Precisión: {self.precision}%)"

    def habilidad_especial(self) -> str:
        return f"{self._nombre} usa Lluvia de Flechas"


# 3. Polimorfismo + Encapsulamiento + Batalla
if __name__ == "__main__":
    guerrero1 = Guerrero("Thorin", 100, 5, 25)
    mago1 = Mago("Gandalf", 80, 5, 120)
    arquero1 = Arquero("Legolas", 90, 5, 95)

    equipo = [guerrero1, mago1, arquero1]

    for personaje in equipo:
        print(personaje.presentarse())
        print(personaje.atacar())
        print(personaje.habilidad_especial())
        print("-" * 40)

    print(guerrero1.recibir_danio(30))
    print("Vida actual del guerrero:", guerrero1.vida)

    # Intento de hacer trampa desde fuera
    guerrero1.__vida = 9999
    print("Vida real tras intentar 'guerrero1.__vida = 9999':", guerrero1.vida)

    # Intento de instanciar Personaje directamente
    try:
        generico = Personaje("Genérico", 100, 1)
    except TypeError as e:
        print("Error al instanciar Personaje:", e)