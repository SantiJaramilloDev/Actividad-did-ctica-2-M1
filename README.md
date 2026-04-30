# Simulación de Yahtzee con el Método de Montecarlo

> **Módulo 1 · Actividad Didáctica 2-M1**  
> Asignatura: **Simulación**  
> Universidad: **IU Digital de Antioquia**  
> Estudiante: **Brayan Santiago Jaramillo Aamézquita**

---

## De qué trata el proyecto

Este proyecto simula partidas de Yahtzee entre 2 jugadores usando el método de Montecarlo. Básicamente, el programa juega miles de partidas de forma automática y al final muestra cuántas veces ganó cada jugador y cuántas veces hubo empate.

La idea es usar los dados (que son aleatorios) para ver cómo se comportan los resultados cuando se repite el juego muchas veces.

---

## Objetivo de la actividad

Aplicar el método de Montecarlo en un programa que simule el juego de Yahtzee clásico con 2 jugadores, y analizar los resultados que se obtienen a partir de los lanzamientos aleatorios de dados.

---

## Cómo funciona

### Los dados

Se usan 5 dados normales de 6 caras. Cada cara tiene la misma probabilidad de salir:

$$P(X = x) = \frac{1}{6} \approx 16.67\%$$

para $x \in \{1, 2, 3, 4, 5, 6\}$.

Los lanzamientos se generan con `random.choice()` de Python, que le da a cada cara la misma chance de salir.

### El método de Montecarlo

Lo que se hace es correr muchas partidas (por defecto **10,000**) para que los resultados sean confiables. Cada partida es un juego completo entre los dos jugadores, y al final se cuentan las victorias y empates de todas las partidas.

### Cómo se juega cada turno

1. **Primer lanzamiento**: se tiran los 5 dados.
2. **Relanzamientos (hasta 2 más)**: se guardan los dados que más se repiten y se vuelven a tirar los demás.
3. **Puntaje**: se suman los valores de los 5 dados al final del turno.
4. **Comparación**: gana el jugador que sacó más puntos.

---

## Estructura del proyecto

```
Actividad didáctica 2-M1/
│
├── simulacion_yahtzee.py   # Código de la simulación
└── README.md               # Este archivo
```

---

## Cómo está organizado el código

El programa tiene dos partes principales:

### Clase `JuegoYahtzee`

| Método | Qué hace |
|--------|----------|
| `__init__()` | Define las caras del dado `[1, 2, 3, 4, 5, 6]` |
| `lanzar_dados(cantidad)` | Lanza *n* dados de forma aleatoria |
| `turno_jugador(nombre)` | Simula un turno completo (hasta 3 lanzamientos) guardando los dados que más se repiten |

### Función `simulacion_montecarlo(iteraciones)`

Esta función corre toda la simulación:
- Juega el número de partidas que se le indique (por defecto 10,000).
- En cada partida simula un turno para cada jugador.
- Va contando las victorias y empates.
- Al final muestra los resultados con cantidades y porcentajes.

---

## Requisitos

- **Python** 3.7 o superior
- No hace falta instalar nada extra (solo usa `random` y `collections` que ya vienen con Python)

---

## Cómo ejecutarlo

```bash
python simulacion_yahtzee.py
```

### Ejemplo de lo que muestra

```
Iniciando simulación de Montecarlo con 10000 partidas...

=== RESULTADOS DE LA SIMULACIÓN ===
Victorias Jugador 1: 4736 (47.36%)
Victorias Jugador 2: 4745 (47.45%)
Empates: 519 (5.19%)
```

> Los números cambian cada vez que se ejecuta porque la simulación es aleatoria.

---

## Resultados y análisis

Corriendo la simulación con **10,000 partidas**, los resultados se ven más o menos así:

| Resultado | Porcentaje aproximado |
|-----------|----------------------|
| Gana Jugador 1 | ~47% |
| Gana Jugador 2 | ~47% |
| Empate | ~5% |

### Qué se puede observar

- Los dos jugadores ganan casi lo mismo (~47% cada uno), lo que tiene sentido porque ninguno tiene ventaja sobre el otro en esta simulación.
- Hay un porcentaje de empates (~5%) que se da porque los dos jugadores usan la misma estrategia.
- Entre más partidas se simulen, más estables se vuelven los resultados. Esto es lo que se conoce como la Ley de los Grandes Números.
- Como los dados son justos, ningún jugador tiene ventaja a largo plazo.

---

## Conclusiones

1. **El método de Montecarlo funciona**: al correr suficientes partidas, los resultados se estabilizan y se vuelven predecibles. Esto muestra que el método es útil para analizar situaciones con componentes aleatorios.

2. **Los dados son justos**: la simetría en los resultados (ambos jugadores ganan casi igual) confirma que los números aleatorios se están generando bien, con la misma probabilidad para cada cara.

3. **El juego es parejo**: como los dos jugadores usan la misma estrategia, ninguno tiene ventaja, que es lo que uno esperaría.

4. **Se puede ajustar fácilmente**: si se quiere más precisión, solo hay que aumentar el número de partidas y los resultados se vuelven más exactos.

5. **Uso práctico del método**: este ejercicio muestra cómo se puede usar Montecarlo para estimar probabilidades en problemas donde no es fácil calcularlas a mano.

---

## Tecnologías usadas

- **Lenguaje**: Python 3
- **Paradigma**: Programación Orientada a Objetos
- **Módulos**: `random` (para los lanzamientos), `collections.Counter` (para contar frecuencias)
- **Método**: Simulación de Montecarlo
