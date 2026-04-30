import random
from collections import Counter

class JuegoYahtzee:
    def __init__(self):
        self.caras_dado = [1, 2, 3, 4, 5, 6]
    
    def lanzar_dados(self, cantidad):
        """Genera un lanzamiento aleatorio con distribución uniforme"""
        return [random.choice(self.caras_dado) for _ in range(cantidad)]
    
    def turno_jugador(self, nombre_jugador):
        """Simula hasta 3 lanzamientos por turno usando un enfoque simple"""
        # Lanzamiento 1: 5 dados
        dados = self.lanzar_dados(5)
        
        # Lanzamientos 2 y 3: Lógica básica de retener los dados repetidos
        for lanzamiento in range(2):
            conteo = Counter(dados)
            # Encontrar el valor que más se repite para conservarlo
            dado_mas_comun, _ = conteo.most_common(1)[0]
            
            # Separar los dados que conservamos de los que volvemos a lanzar
            dados_conservados = [d for d in dados if d == dado_mas_comun]
            dados_a_lanzar = 5 - len(dados_conservados)
            
            if dados_a_lanzar == 0:
                break # Ya tenemos un Yahtzee (5 iguales)
                
            # Volvemos a lanzar los restantes
            nuevos_dados = self.lanzar_dados(dados_a_lanzar)
            dados = dados_conservados + nuevos_dados
            
        # Calcular un puntaje básico (suma de los dados como ejemplo)
        puntaje_turno = sum(dados)
        return dados, puntaje_turno

def simulacion_montecarlo(iteraciones=1000):
    """Ejecuta miles de partidas para obtener resultados estadísticos"""
    juego = JuegoYahtzee()
    victorias_j1 = 0
    victorias_j2 = 0
    empates = 0
    
    print(f"Iniciando simulación de Montecarlo con {iteraciones} partidas...\n")
    
    for i in range(iteraciones):
        # Simulación de 1 ronda completa para 2 jugadores
        dados_j1, pt_j1 = juego.turno_jugador("Jugador 1")
        dados_j2, pt_j2 = juego.turno_jugador("Jugador 2")
        
        if pt_j1 > pt_j2:
            victorias_j1 += 1
        elif pt_j2 > pt_j1:
            victorias_j2 += 1
        else:
            empates += 1

    # Resultados de la simulación
    print("=== RESULTADOS DE LA SIMULACIÓN ===")
    print(f"Victorias Jugador 1: {victorias_j1} ({(victorias_j1/iteraciones)*100:.2f}%)")
    print(f"Victorias Jugador 2: {victorias_j2} ({(victorias_j2/iteraciones)*100:.2f}%)")
    print(f"Empates: {empates} ({(empates/iteraciones)*100:.2f}%)")

# Ejecutar el programa
if __name__ == "__main__":
    simulacion_montecarlo(10000) # Probamos con 10,000 partidas