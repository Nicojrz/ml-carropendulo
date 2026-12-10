# Constantes compartidas: física, entrenamiento, ventana y rutas
import os

# Física y prueba
DT = 0.02                      # segundos por paso de CartPole
TEST_SECONDS = 30 * 60         # duración de la prueba real
TEST_STEPS = int(TEST_SECONDS / DT)
INIT_ANG_VEL = (0.3, 1.0)      # rango de velocidad angular inicial (rad/s)
NUDGE = 0.5                    # velocidad angular (rad/s) que agrega cada empujón con las flechas
FALL_PENALTY = -10.0           # penalización al caer
CENTER_PENALTY = 1.0           # penalización por metro lejos del centro

# Entrenamiento
LEARNING_RATE = 5.0
GAMMA = 0.999
EPISODES_PER_GEN = 10
MAX_TRAIN_STEPS = 5000         # pasos máximos por episodio de entrenamiento
GENERATIONS = 1000
CHECKS = 10                    # prueba greedy de 30 min simulados antes de guardar
GHOSTS = 8                     # generaciones anteriores mostradas como fantasmas

# Ventana
WIDTH, HEIGHT = 900, 560
FPS = 50
EXAGGERATE = 4                 # multiplicador visual del ángulo con la tecla b
INFO_REFRESH = 0.5             # segundos entre actualizaciones del panel de estado
SCALE = 150                    # píxeles por metro
BG = (245, 245, 240)
CART = (40, 90, 160)
POLE = (200, 80, 40)
TEXT = (30, 30, 30)
FORCE = (40, 150, 70)

# Rutas
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "policy.npy")
