# Entrenamiento por generaciones con fantasmas de generaciones anteriores
from collections import deque

import numpy as np

import config
from agent import Policy
from env import make_env, reset_env, step_env


# Juega un episodio y devuelve estados, gradientes y recompensas
def run_episode(env, policy, max_steps):
    state = reset_env(env)
    states, grads, rewards = [state], [], []
    for _ in range(max_steps):
        action, grad = policy.act(state)
        state, reward, fell = step_env(env, action)
        states.append(state)
        grads.append(grad)
        rewards.append(reward)
        if fell:
            break
    return np.array(states), np.array(grads), rewards


# Cuenta cuántos pasos equilibra la política greedy (máximo 30 min simulados)
def greedy_steps(env, policy):
    state = reset_env(env)
    for step in range(config.TEST_STEPS):
        state, _, fell = step_env(env, policy.best_action(state))
        if fell:
            return step
    return config.TEST_STEPS


# Puntúa la generación; si ya es buena, la verifica con pruebas greedy
def score(env, policy, avg):
    if avg < 0.9 * config.MAX_TRAIN_STEPS:
        return avg
    return avg + min(greedy_steps(env, policy) for _ in range(config.CHECKS))


# Entrena la política y muestra cada generación con sus fantasmas
def train(window=None):
    env, policy = make_env(), Policy()
    ghosts = deque(maxlen=config.GHOSTS)
    best_score = -np.inf
    for gen in range(1, config.GENERATIONS + 1):
        runs = [run_episode(env, policy, config.MAX_TRAIN_STEPS) for _ in range(config.EPISODES_PER_GEN)]
        policy.update([(grads, rewards) for _, grads, rewards in runs])
        avg = np.mean([len(rewards) for _, _, rewards in runs])
        gen_score = score(env, policy, avg)
        if gen_score >= best_score:
            best_score = gen_score
            policy.save()
        print(f"Generación {gen}: promedio {avg:.0f} pasos, puntaje {gen_score:.0f}")
        if gen_score >= avg + config.TEST_STEPS:
            print("¡Listo! La política equilibró 30 minutos simulados. Ejecuta: ./run.sh test")
            break
        best = max(runs, key=lambda r: len(r[2]))[0]
        if window and not window.replay(best, list(ghosts), gen, avg):
            break
        ghosts.append(best)
    else:
        print("Se alcanzó el máximo de generaciones; quedó guardada la mejor política.")
