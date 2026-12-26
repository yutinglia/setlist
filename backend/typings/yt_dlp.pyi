"""The yt-dlp API used by Setlist, including fractional timeouts and partial snapshots.

The published stubs currently require integer delays and a video ID even when
sanitizing a comment-only payload. Keep this surface aligned with the runtime pin.
"""

from collections.abc import Mapping
from typing import Self

class _Version:
    __version__: str

version: _Version

class YoutubeDL:
    def __init__(self, params: Mapping[str, object] | None = None) -> None: ...
    def __enter__(self) -> Self: ...
    def __exit__(self, *args: object) -> None: ...
    def extract_info(
        self, url: str, download: bool = True
    ) -> dict[str, object] | None: ...
    @staticmethod
    def sanitize_info(
        info_dict: dict[str, object], remove_private_keys: bool = False
    ) -> dict[str, object]: ...
