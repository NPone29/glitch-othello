# Title : Script qui gère les chemins de ressources pour l'executable en .exe
# Author : pj43svh & NPone29
# Date : 08.01.2026
# Version : 1.2.1


import subprocess
import os
import sys

def resource_path(rel_path):
    """
    Retourne le chemin absolu utilisable à l'exécution.
    Fonctionne normalement et dans les bundles PyInstaller (--onefile) via sys._MEIPASS.
    """
    try:
        base = sys._MEIPASS
    except Exception:
        base = os.path.abspath(os.path.dirname(__file__))
    return os.path.join(base, rel_path)

def restart_game():
    """Relance le jeu proprement, en .py comme en .exe, puis ferme l'instance actuelle."""
    if getattr(sys, "frozen", False):
        args = [sys.executable]
    else:
        main_py = os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")
        args = [sys.executable, main_py]

    env = os.environ.copy()

    # Indique à PyInstaller que c'est une nouvelle instance indépendante
    env["PYINSTALLER_RESET_ENVIRONMENT"] = "1"

    subprocess.Popen(args, cwd=os.getcwd(), env=env) 
    os._exit(0)