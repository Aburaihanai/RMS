# srm_system/settings/__init__.py
from .base import *

try:
    from .development import *
except ImportError:
    pass

import importlib

try:
    prod = importlib.import_module(f"{__package__}.production")
    for k, v in vars(prod).items():
        if k.isupper():
            globals()[k] = v
except ImportError:
    # production settings not present; ignore
    pass