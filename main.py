# ============================================================
# main.py  -  Help Desk Expert System
# Entry point: initialises and launches the Tkinter GUI.
# ============================================================
# Experiment No.: 06
# Aim: Implement a Help Desk Management Expert System
# Components:
#   1. Knowledge Base   -> knowledge_base.py
#   2. Inference Engine -> inference_engine.py
#   3. User Interface   -> ui.py  (launched here)
# ============================================================

import sys

# Friendly error if tkinter is missing (rare on standard Python)
try:
    import tkinter as tk
except ImportError:
    print("ERROR: tkinter is not installed.")
    print("On Linux run:  sudo apt-get install python3-tk")
    sys.exit(1)

from ui import HelpDeskApp


def main():
    app = HelpDeskApp()
    app.mainloop()


if __name__ == "__main__":
    main()
