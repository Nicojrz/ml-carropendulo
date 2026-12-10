# Prueba de 30 minutos reales con contador
import time

import config
from agent import Policy
from env import make_env, reset_env, step_env
from gui import Window


# Formatea segundos como MM:SS
def fmt(seconds):
    seconds = max(0, int(seconds))
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


# Ejecuta la política entrenada en tiempo real durante 30 minutos
def test():
    policy = Policy()
    policy.load()
    window, env = Window("Prueba de 30 minutos"), make_env()
    state, steps, fell = reset_env(env), 0, False
    start = time.time()
    while window.handle_events():
        target = min(time.time() - start, config.TEST_SECONDS) / config.DT
        while steps < target and not fell:
            state, _, fell = step_env(env, policy.best_action(state))
            steps += 1
        balanced = steps * config.DT
        status = "FALLÓ" if fell else "ÉXITO" if balanced >= config.TEST_SECONDS else "Equilibrando..."
        window.begin_frame()
        window.draw_cart(state)
        window.draw_text([f"Tiempo restante: {fmt(config.TEST_SECONDS - balanced)}",
                          f"Tiempo equilibrado: {fmt(balanced)}", status, "Esc: salir"])
        window.end_frame()
