# Punto de entrada: elige entrenar o probar
import argparse
import os

import config
from gui import Window
from test import test
from train import train


# Lee el modo de la línea de comandos y lo ejecuta
def main():
    parser = argparse.ArgumentParser(description="Carro péndulo con aprendizaje por refuerzo")
    parser.add_argument("mode", choices=["train", "test"])
    args = parser.parse_args()
    if args.mode == "train":
        train(Window("Entrenamiento"))
    elif not os.path.exists(config.MODEL_PATH):
        print("No hay modelo entrenado. Ejecuta primero: ./run.sh train")
    else:
        test()


if __name__ == "__main__":
    main()
