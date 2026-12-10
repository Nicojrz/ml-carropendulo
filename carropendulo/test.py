# Prueba de 30 minutos reales con contador y estado del robot
import math
import time

import config
from agent import Policy
from env import make_env, reset_env, step_env
from gui import Window


# Formatea segundos como MM:SS
def fmt(seconds):
    seconds = max(0, int(seconds))
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


# Devuelve "derecha" o "izquierda" según el signo
def side(value):
    return "derecha" if value >= 0 else "izquierda"


# Describe en texto el estado físico y lo que hace el robot
def describe(state, action, pushes_right, steps, init_vel):
    x, v, theta, omega = state
    share = 100 * pushes_right / max(steps, 1)
    return [f"Posición: {abs(x):.2f} m a la {side(x)}",
            f"Velocidad carro: {abs(v):.2f} m/s a la {side(v)}",
            f"Ángulo palo: {abs(math.degrees(theta)):.1f}° a la {side(theta)}",
            f"Giro palo: {abs(math.degrees(omega)):.1f}°/s a la {side(omega)}",
            f"Acción: empuja a la {side(action - 0.5)}",
            f"Empujes: {share:.0f}% der. / {100 - share:.0f}% izq.",
            f"Giro inicial: {abs(math.degrees(init_vel)):.0f}°/s a la {side(init_vel)}"]


# Ejecuta la política entrenada en tiempo real durante 30 minutos
def test():
    policy = Policy()
    policy.load()
    window, env = Window("Prueba de 30 minutos"), make_env()
    state, steps, fell, pushes_right = reset_env(env), 0, False, 0
    init_vel, action = state[3], policy.best_action(state)
    start = time.time()
    while window.handle_events():
        target = min(time.time() - start, config.TEST_SECONDS) / config.DT
        while steps < target and not fell:
            action = policy.best_action(state)
            state, _, fell = step_env(env, action)
            pushes_right += action
            steps += 1
        balanced = steps * config.DT
        status = "FALLÓ" if fell else "ÉXITO" if balanced >= config.TEST_SECONDS else "Equilibrando..."
        window.begin_frame()
        window.draw_cart(state)
        window.draw_force(state, action)
        window.draw_text([f"Tiempo restante: {fmt(config.TEST_SECONDS - balanced)}",
                          f"Tiempo equilibrado: {fmt(balanced)}", status, "Esc: salir"])
        window.draw_text(describe(state, action, pushes_right, steps, init_vel), config.WIDTH // 2)
        window.end_frame()
