#!/usr/bin/env python3
"""Re-signs an APK with APK Signature Scheme v2, leaving every ZIP entry where it is.

The existing APK Signing Block (v2/v3 signatures of the debug key) is taken out and a new one with a single
v2 signer goes in its place, so the entries' offsets and alignment (Banana Native stores its native
libraries uncompressed at 16 KiB boundaries) do not change: only the central directory moves, by the
difference in block size. v2 alone is enough for Android 7.0 and later; Banana Native needs Android 13.

Usage: sign_apk_v2.py <in.apk> <out.apk> <keystore.p12> [--storepass android]
Needs the 'cryptography' package. The key is RSA, signed as RSASSA-PKCS1-v1_5 with SHA-256 (algorithm 0x0103).
"""
import argparse
import hashlib
import struct
import sys

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.serialization import pkcs12

MAGIC = b"APK Sig Block 42"
V2_ID = 0x7109871A
ALGO = 0x0103          # RSASSA-PKCS1-v1_5 with SHA2-256, 1 MiB chunks
CHUNK = 1 << 20


def lp(b):
    """Length-prefixed (uint32 little-endian)."""
    return struct.pack("<I", len(b)) + b


def find_eocd(data):
    # The EOCD record is at the end, possibly followed by a comment of up to 65535 bytes.
    start = max(0, len(data) - 22 - 0xFFFF)
    i = data.rfind(b"PK\x05\x06", start)
    while i >= 0:
        comment_len = struct.unpack_from("<H", data, i + 20)[0]
        if i + 22 + comment_len == len(data):
            return i
        i = data.rfind(b"PK\x05\x06", start, i)
    raise ValueError("no ZIP end-of-central-directory record")


def split(data):
    """(entries, central directory, EOCD, offset of the CD field in the EOCD) without any signing block."""
    eocd = find_eocd(data)
    cd_size, cd_off = struct.unpack_from("<II", data, eocd + 12)
    if cd_off + cd_size != eocd:
        raise ValueError("central directory does not end at the EOCD (ZIP64 or extra data: not supported)")
    entries_end = cd_off
    if cd_off >= 32 and data[cd_off - 16:cd_off] == MAGIC:
        block_size = struct.unpack_from("<Q", data, cd_off - 24)[0]
        start = cd_off - (block_size + 8)
        if start < 0 or struct.unpack_from("<Q", data, start)[0] != block_size:
            raise ValueError("damaged APK Signing Block")
        entries_end = start
    return data[:entries_end], data[cd_off:eocd], data[eocd:]


def digest(sections):
    chunk_digests = []
    for sec in sections:
        for i in range(0, len(sec), CHUNK):
            c = sec[i:i + CHUNK]
            chunk_digests.append(hashlib.sha256(b"\xa5" + struct.pack("<I", len(c)) + c).digest())
    return hashlib.sha256(b"\x5a" + struct.pack("<I", len(chunk_digests)) + b"".join(chunk_digests)).digest()


def eocd_with_cd_offset(eocd, offset):
    return eocd[:16] + struct.pack("<I", offset) + eocd[20:]


def sign(apk, key, cert_der):
    entries, cd, eocd = split(apk)
    # The digest covers the EOCD with the CD offset pointing at where the signing block will start.
    d = digest([entries, cd, eocd_with_cd_offset(eocd, len(entries))])
    signed_data = (lp(lp(struct.pack("<I", ALGO) + lp(d)))   # digests
                   + lp(lp(cert_der))                         # certificates
                   + lp(b""))                                 # additional attributes
    sig = key.sign(signed_data, padding.PKCS1v15(), hashes.SHA256())
    pub = key.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    signer = lp(signed_data) + lp(lp(struct.pack("<I", ALGO) + lp(sig))) + lp(pub)
    v2_value = lp(lp(signer))
    pair = struct.pack("<Q", 4 + len(v2_value)) + struct.pack("<I", V2_ID) + v2_value
    size = len(pair) + 8 + 16
    block = struct.pack("<Q", size) + pair + struct.pack("<Q", size) + MAGIC
    new_cd_off = len(entries) + len(block)
    return entries + block + cd + eocd_with_cd_offset(eocd, new_cd_off)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("apk_in")
    ap.add_argument("apk_out")
    ap.add_argument("keystore")
    ap.add_argument("--storepass", default="android")
    a = ap.parse_args()
    with open(a.keystore, "rb") as fh:
        key, cert, _ = pkcs12.load_key_and_certificates(fh.read(), a.storepass.encode())
    if not isinstance(key, rsa.RSAPrivateKey):
        sys.exit("only RSA keys are supported")
    with open(a.apk_in, "rb") as fh:
        apk = fh.read()
    out = sign(apk, key, cert.public_bytes(serialization.Encoding.DER))
    with open(a.apk_out, "wb") as fh:
        fh.write(out)
    print(f"signed {a.apk_out}: certificate SHA-256 {hashlib.sha256(cert.public_bytes(serialization.Encoding.DER)).hexdigest()}")


if __name__ == "__main__":
    main()
