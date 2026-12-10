#!/usr/bin/env bash
# Instala el ambiente conda o ejecuta el entrenamiento / la prueba
set -e
cd "$(dirname "$0")"
ENV_NAME=carropendulo
PACKAGES="python=3.11 numpy pygame gymnasium"

# Ejecuta el programa de Python dentro del ambiente conda
run_py() {
  conda run --no-capture-output -n "$ENV_NAME" python carropendulo/main.py "$@"
}

case "$1" in
  install)
    conda create -y -n "$ENV_NAME" --override-channels -c conda-forge $PACKAGES
    ;;
  train) run_py train ;;
  test) run_py test ;;
  *)
    echo "Uso: ./run.sh [install|train|test]"
    exit 1
    ;;
esac
