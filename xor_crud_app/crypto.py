import base64

def _keystream(key: bytes, length: int):

    out = bytearray()
    counter = 0
    while len(out) < length:
        counter_bytes = counter.to_bytes(4, 'little')
        block = key + counter_bytes
        out.extend(block)
        counter += 1
    return bytes(out[:length])

def xor_bytes(data: bytes, key: str) -> bytes:
    key_bytes = key.encode('utf-8')
    ks = _keystream(key_bytes, len(data))
    return bytes(a ^ b for a, b in zip(data, ks))

def encrypt_text(plain: str, key: str) -> str:
    cipher = xor_bytes(plain.encode('utf-8'), key)
    return base64.b64encode(cipher).decode('ascii')

def decrypt_text(cipher_b64: str, key: str) -> str:
    try:
        cipher = base64.b64decode(cipher_b64)
    except Exception:
        return "<invalid base64>"
    plain_bytes = xor_bytes(cipher, key)
    try:
        return plain_bytes.decode('utf-8')
    except Exception:
        return "<invalid utf-8 after decrypt>"
