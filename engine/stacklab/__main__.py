"""``python -m stacklab``: the same as the ``stacklab`` command."""

import sys

from stacklab.cli import main

if __name__ == "__main__":
    sys.exit(main())
