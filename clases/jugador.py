import random

class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.vida = 100
        self.nivel = 1
        self.experiencia = 0

    def atacar(self):
        return random.randint(10, 20) * self.nivel
    
    def recibir_dano(self, dano):
        self.vida -= dano
        if self.vida < 0:
            print(f"{self.nombre} GameOver, you petisuis")

    def ganar_experiencia(self, puntos):
        self.experiencia += puntos
        if self.experiencia >= 100:
            self.nivel += 1
            self.experiencia = 0
            print(f"{self.nombre} ha subido al nivel {self.nivel}!")
