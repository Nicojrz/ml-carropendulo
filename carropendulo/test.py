# Prueba de 30 minutos reales con contador y estado del robot
import math
import time

import config
from agent import Policy
from env import make_env, nudge_env, reset_env, step_env
from gui import Window


# Formatea segundos como MM:SS
def fmt(seconds):
    seconds = max(0, int(seconds))
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


# Devuelve "derecha" o "izquierda" según el signo
def side(value):
    return "derecha" if value >= 0 else "izquierda"


# Describe en texto el estado físico y lo que hace el robot
def describe(state, recent, share, init_vel):
    x, v, theta, omega = state
    return [f"Posición: {abs(x):.2f} m a la {side(x)}",
            f"Velocidad carro: {abs(v):.2f} m/s a la {side(v)}",
            f"Ángulo palo: {abs(math.degrees(theta)):.1f}° a la {side(theta)}",
            f"Giro palo: {abs(math.degrees(omega)):.1f}°/s a la {side(omega)}",
            f"Acción: empuja más a la {side(recent - 50)} ({max(recent, 100 - recent):.0f}%)",
            f"Empujes totales: {share:.0f}% der. / {100 - share:.0f}% izq.",
            f"Giro inicial: {abs(math.degrees(init_vel)):.0f}°/s a la {side(init_vel)}"]


# Ejecuta la política entrenada en tiempo real durante 30 minutos
def test():
    policy = Policy()
    policy.load()
    window, env = Window("Prueba de 30 minutos"), make_env()
    state, steps, fell = reset_env(env), 0, False
    init_vel, total_right, recent_right, recent_steps = state[3], 0, 0, 0
    start = last_info = time.time()
    info, push = [], None
    nudges, last_nudge, nudge_dir = 0, -1.0, 0
    while window.handle_events():
        if window.nudge and not fell and steps < config.TEST_STEPS:
            state = nudge_env(env, window.nudge)
            nudges, last_nudge, nudge_dir = nudges + 1, time.time(), window.nudge
        window.nudge = 0
        target = min(time.time() - start, config.TEST_SECONDS) / config.DT
        while steps < target and not fell:
            action = policy.best_action(state)
            state, _, fell = step_env(env, action)
            total_right += action
            recent_right += action
            recent_steps += 1
            steps += 1
        if time.time() - last_info >= config.INFO_REFRESH and recent_steps:
            recent = 100 * recent_right / recent_steps
            info = describe(state, recent, 100 * total_right / steps, init_vel)
            push = int(recent >= 50)
            last_info, recent_right, recent_steps = time.time(), 0, 0
        balanced = steps * config.DT
        status = "FALLÓ" if fell else "ÉXITO" if balanced >= config.TEST_SECONDS else "Equilibrando..."
        window.begin_frame()
        window.draw_cart(state)
        window.draw_text([f"Tiempo restante: {fmt(config.TEST_SECONDS - balanced)}",
                          f"Tiempo equilibrado: {fmt(balanced)}", status, f"Empujones: {nudges}",
                          "flechas: empujar   v: parámetros", "b: exagerar ángulo   Esc: salir"])
        if window.exaggerate:
            window.draw_text([f"Ángulo exagerado x{config.EXAGGERATE}"], 15, config.HEIGHT - 45)
        if time.time() - last_nudge < config.INFO_REFRESH:
            window.draw_nudge(state, nudge_dir)
        if window.show_info and push is not None:
            window.draw_force(state, push)
            window.draw_text(info, config.WIDTH // 2)
        window.end_frame()
