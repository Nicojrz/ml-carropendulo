# Política lineal softmax entrenada con REINFORCE
import os

import numpy as np

import config


class Policy:
    # Inicia pesos pequeños aleatorios de 4 estados x 2 acciones
    def __init__(self):
        self.W = np.random.randn(4, 2) * 0.01

    # Probabilidades de cada acción para un estado
    def probs(self, state):
        z = state @ self.W
        e = np.exp(z - z.max())
        return e / e.sum()

    # Muestrea una acción y devuelve el gradiente de su log-probabilidad
    def act(self, state):
        p = self.probs(state)
        action = int(np.random.random() < p[1])
        grad = np.outer(state, np.eye(2)[action] - p)
        return action, grad

    # Elige la acción más probable (para la prueba)
    def best_action(self, state):
        return int(np.argmax(state @ self.W))

    # Ajusta los pesos con los retornos de varios episodios
    def update(self, episodes):
        returns = np.concatenate([discount(rewards) for _, rewards in episodes])
        grads = np.concatenate([grads for grads, _ in episodes])
        returns = (returns - returns.mean()) / (returns.std() + 1e-8)
        self.W += config.LEARNING_RATE * np.einsum("t,tij->ij", returns, grads) / len(returns)

    # Guarda los pesos en disco
    def save(self):
        os.makedirs(os.path.dirname(config.MODEL_PATH), exist_ok=True)
        np.save(config.MODEL_PATH, self.W)

    # Carga los pesos desde disco
    def load(self):
        self.W = np.load(config.MODEL_PATH)


# Calcula los retornos descontados de una lista de recompensas
def discount(rewards):
    out = np.zeros(len(rewards))
    total = 0.0
    for t in reversed(range(len(rewards))):
        total = rewards[t] + config.GAMMA * total
        out[t] = total
    return out
