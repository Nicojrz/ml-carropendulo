Plan para implementar el simulador de carro péndulo con aprendizaje por refuerzo.

## Objetivo

- Un carro debe equilibrar un palo que inicia con velocidad angular aleatoria hacia un lado.
- El agente aprende con REINFORCE (policy gradient) a partir de sus intentos y penalizaciones.
- Meta final: mantener el palo equilibrado 30 minutos reales en modo prueba.

## Estructura

```
carropendulo/
  config.py   # constantes compartidas (física, entrenamiento, colores, rutas)
  env.py      # crea el ambiente de gymnasium con velocidad inicial aleatoria
  agent.py    # política lineal en numpy, acción, actualización y guardado
  train.py    # ciclo de entrenamiento por generaciones
  test.py     # prueba de 30 minutos en tiempo real
  gui.py      # dibujo con pygame: carro, palo, fantasmas y contador
  main.py     # punto de entrada: elige entrenar o probar
models/policy.npy   # política entrenada
run.sh
```

## Dependencias

- Python 3.11, `gymnasium`, `numpy`, `pygame`.
- No usar PyTorch ni otras librerías: la política lineal en numpy es suficiente para CartPole.

## Pasos

1. **config.py**
   - Definir `DT = 0.02` (paso de CartPole) y `TEST_SECONDS = 1800`.
   - Rango de velocidad angular inicial, tasa de aprendizaje (5.0), gamma (0.999), episodios por generación.
   - Ruta del modelo guardado (`models/policy.npy`).

2. **env.py**
   - `make_env()`: crea `CartPole-v1` sin límite de pasos (`max_episode_steps=None`).
   - `reset_env(env)`: reinicia y asigna una velocidad angular aleatoria con signo aleatorio al estado.
   - La recompensa es +1 por paso vivo, menos una penalización por alejarse del centro, y -10 al caer.

3. **agent.py**
   - `Policy`: pesos `W` de 4x2 con softmax.
   - `act(state)`: devuelve acción muestreada y su gradiente de log-probabilidad.
   - `update(grads, rewards)`: calcula retornos descontados, los normaliza y ajusta `W`.
   - `save()` / `load()` con `np.save` / `np.load`.

4. **train.py**
   - `run_episode(env, policy)`: juega un episodio y devuelve estados, gradientes y recompensas (función reutilizada por prueba y entrenamiento).
   - `train()`: por cada generación juega N episodios, actualiza la política y guarda la mejor trayectoria como fantasma.
   - Limitar la duración de un episodio de entrenamiento (p. ej. 5000 pasos) para avanzar rápido.
   - Cuando el promedio llega al 90% del límite, verificar la política greedy 10 veces por 30 min simulados.
   - Guardar el modelo al mejorar y terminar cuando pase todas las verificaciones.

5. **gui.py**
   - `Window`: inicializa pygame y convierte coordenadas del ambiente a píxeles.
   - `draw_cart(state, alpha)`: dibuja carro y palo; el mismo método dibuja al agente actual (opaco) y a los fantasmas (transparentes).
   - `draw_text(lines)`: muestra generación, recompensa, velocidad y contador.
   - Teclas: `+`/`-` cambian la velocidad de simulación, `espacio` oculta el render para entrenar a máxima velocidad, `Esc` sale.

6. **Fantasmas**
   - Guardar los estados de la mejor trayectoria de las últimas K generaciones.
   - Al mostrar una generación, reproducir en paralelo sus fantasmas con transparencia que aumenta con la antigüedad.

7. **test.py**
   - `test()`: carga el modelo, usa acción greedy (máxima probabilidad) y avanza a tiempo real con `clock.tick(1/DT)`.
   - Contador regresivo `MM:SS` desde 30:00 basado en tiempo real.
   - Mostrar "ÉXITO" al llegar a cero o "FALLÓ" con el tiempo logrado.

8. **main.py**
   - `argparse` con subcomandos `train` y `test`.

9. **run.sh**
   - `./run.sh install`: crea el ambiente conda `carropendulo` solo con conda-forge (evita los términos de servicio de los canales de Anaconda).
   - `./run.sh train`: ejecuta el entrenamiento con interfaz.
   - `./run.sh test`: ejecuta la prueba de 30 minutos.
   - Mostrar ayuda si el argumento no es válido.

## Reglas de código

- Código sencillo, separado por archivos y funciones pequeñas.
- Un comentario simple de una línea por archivo y por función.
- No repetir código: la simulación de un paso y el dibujo se comparten entre entrenamiento y prueba.
- Sin abstracciones ni librerías innecesarias.

## Verificación

- `./run.sh install` termina sin errores.
- En entrenamiento la recompensa promedio sube entre generaciones y se ven los fantasmas.
- Con el render oculto el entrenamiento corre mucho más rápido.
- `./run.sh test` muestra el contador y el palo se mantiene en pie los 30 minutos.
