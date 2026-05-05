#!/usr/bin/env python3
from pathlib import Path
from zipfile import ZipFile

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


DUMP_PATH = Path("files/stealer.DMP")
ZIP_PATH = Path("files/stealer.zip")
CHECKSUM_REQUEST = b"POST /checksum HTTP/1.1"
KEY = bytes.fromhex(
    "848e69c1783a4ca1b27d85cbefa785cb0a5e3fc49d3576766985e99189ef7645"
)


def load_dump() -> bytes:
    if DUMP_PATH.exists():
        return DUMP_PATH.read_bytes()

    with ZipFile(ZIP_PATH) as zf:
        return zf.read("stealer.DMP")


def main() -> None:
    dump = load_dump()

    request_offset = dump.index(CHECKSUM_REQUEST)
    body_offset = dump.index(b"\r\n\r\n", request_offset) + 4

    # Content-Length for /checksum is 72 bytes. The payload format is:
    # 12-byte AES-GCM nonce || ciphertext || 16-byte authentication tag.
    payload = dump[body_offset : body_offset + 72]
    nonce = payload[:12]
    encrypted = payload[12:]

    flag = AESGCM(KEY).decrypt(nonce, encrypted, None)
    print(flag.decode())


if __name__ == "__main__":
    main()
