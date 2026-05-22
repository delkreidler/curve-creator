import os
from pathlib import Path

#PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_ROOT = Path(__file__).resolve().parent.parent

UI_FOLDER = os.path.join(PROJECT_ROOT, 'ui')
UI_FILE = 'mainWindowCurve.ui'


print(f"PROJECT_ROOT: {PROJECT_ROOT}")