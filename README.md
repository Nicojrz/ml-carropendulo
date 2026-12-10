# Carro péndulo con aprendizaje por refuerzo

Un carro aprende a equilibrar un palo que inicia con velocidad aleatoria hacia un lado.

## Requisitos

- macOS o Linux con conda.

## Uso

```
./run.sh install   # crea el ambiente conda
./run.sh train     # entrena con interfaz gráfica
./run.sh test      # prueba de 30 minutos reales
```

## Entrenamiento

- Usa REINFORCE con una política lineal en numpy.
- Cada generación muestra su mejor intento y los anteriores como fantasmas.
- Teclas: `+`/`-` velocidad, `espacio` ocultar para entrenar más rápido, `Esc` salir.
- Termina solo cuando la política equilibra 30 minutos simulados en 10 verificaciones.

## Prueba

- Carga `models/policy.npy` (incluye un modelo ya entrenado).
- Muestra un contador regresivo desde 30:00 y el resultado: ÉXITO o FALLÓ.
- Muestra posición, velocidades, ángulo, acción (con flecha) y empujes cada 0.5 s; `v` los oculta o muestra.
- Las flechas ← → dan empujones al palo para intentar desequilibrarlo.
- La tecla `b` exagera el ángulo dibujado x4 (solo visual).

## Estructura

- `carropendulo/config.py`: constantes.
- `carropendulo/env.py`: ambiente de gymnasium.
- `carropendulo/agent.py`: política y aprendizaje.
- `carropendulo/train.py`: entrenamiento.
- `carropendulo/test.py`: prueba.
- `carropendulo/gui.py`: interfaz con pygame.
- `carropendulo/main.py`: punto de entrada.
