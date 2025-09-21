from clases.jugador import Jugador
from clases.enemigo import Enemigo
import random

def main():
    nombre_jugador = input("Bienvenido! Ingresa el nombre de tu jugador: ")
    jugador = Jugador(nombre_jugador)
    enemigos = [
        Enemigo("Goblin", 50, 10), 
        Enemigo("Orco", 80, 15), 
        Enemigo("Dragón", 150, 25)
    ]
    print("Comienza la aventura")

    while True:
        enemigo_actual = random.choice(enemigos)
        print(f"Te encuentras con un {enemigo_actual.nombre} con {enemigo_actual.salud} de salud")

        while enemigo_actual.salud > 0 and jugador.vida > 0:
            accion = input("¿Qué deseas hacer? (atacar/huir): ").lower()
            if accion == "atacar":
                dano_jugador = jugador.atacar()
                enemigo_derrotado = enemigo_actual.recibir_dano(dano_jugador)
                print(f"{jugador.nombre} ataca al {enemigo_actual.nombre} y le causa {dano_jugador} de daño.")
                
                if enemigo_derrotado:
                    puntos_experiencia = random.randint(20, 50)
                    jugador.ganar_experiencia(puntos_experiencia)
                    print(f"{jugador.nombre} gana {puntos_experiencia} puntos de experiencia.")
                    break
                
                dano_enemigo = enemigo_actual.atacar()
                jugador.recibir_dano(dano_enemigo)
                print(f"{enemigo_actual.nombre} ataca a {jugador.nombre} y le causa {dano_enemigo} de daño.")
            
            elif accion == "huir":
                print(f"{jugador.nombre} ha huido del combate.")
                break
            else:
                print("Acción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()