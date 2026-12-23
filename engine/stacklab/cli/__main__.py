"""``python -m stacklab.cli``: the launchers use it, because Windows locks a running ``stacklab.exe``."""

import sys

from stacklab.cli import main

if __name__ == "__main__":
    sys.exit(main())
