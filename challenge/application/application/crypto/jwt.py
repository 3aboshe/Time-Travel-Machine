import json
from hashlib import sha512
from base64 import b64encode, b64decode
from Crypto.Util.number import bytes_to_long, long_to_bytes

class Tokenizer:
    def __init__(self):
        pass

    def create_token(self, user):
        header = b64encode(json.dumps({'alg': 'RSA1k24', 'typ': 'JWT'}).encode()).rstrip(b'=')
        payload = b64encode(json.dumps({'username': user.username}).encode())
        signature = self.sign(user, header + b'.' + payload)
        return b'.'.join([header, payload, signature]).decode()
    
    def sign(self, user, msg):
        n, _, _, _, d, _ = user.key
        h = bytes_to_long(sha512(msg).digest())
        sig = pow(h, d, n)
        return b64encode(long_to_bytes(sig))

    def verify_token(self, user, token):
        n, e, _, _, _, _ = user.key
        header, payload, signature = token.split('.')
        s = bytes_to_long(b64decode(signature))
        h = bytes_to_long(sha512((header + '.' + payload).encode()).digest())
        return h == pow(s, e, n)

    def check_admin(self, token):
        _, payload, _ = token.split('.')
        payload_json = json.loads(b64decode(payload).decode())
        username = payload_json['username']
        return username == 'HTBAdministrator1337'