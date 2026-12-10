# Ambiente de gymnasium con velocidad angular inicial aleatoria
import numpy as np
from gymnasium.envs.classic_control.cartpole import CartPoleEnv

import config


# Crea el ambiente CartPole sin límite de pasos
def make_env():
    return CartPoleEnv()


# Reinicia el ambiente con el palo girando hacia un lado aleatorio
def reset_env(env):
    env.reset()
    sign = np.random.choice([-1, 1])
    env.state[3] = sign * np.random.uniform(*config.INIT_ANG_VEL)
    return np.array(env.state, dtype=np.float64)


# Avanza un paso y devuelve estado, recompensa y si cayó
def step_env(env, action):
    state, _, fell, _, _ = env.step(action)
    reward = config.FALL_PENALTY if fell else 1.0 - config.CENTER_PENALTY * abs(state[0])
    return np.array(state, dtype=np.float64), reward, fell


# Empuja el palo sumando velocidad angular hacia un lado (-1 izquierda, 1 derecha)
def nudge_env(env, direction):
    env.state[3] += direction * config.NUDGE
    return np.array(env.state, dtype=np.float64)
