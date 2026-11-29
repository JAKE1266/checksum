"""checksum —— 零依赖的批量校验和生成与校验命令行工具。

::

    from checksum import file_digest, verify_manifest

    print(file_digest("backup.zip", "sha256"))
"""

from checksum.core.manifest import (file_digest, format_manifest_line,
                                    parse_manifest_text, verify_manifest)

__version__ = "1.0.1"

__all__ = ["file_digest", "format_manifest_line", "parse_manifest_text",
           "verify_manifest", "__version__"]
