"""支持 ``python -m checksum`` 直接运行。"""

import sys

from checksum.cli import main

if __name__ == "__main__":
    sys.exit(main())
