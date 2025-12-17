import random, hashlib, os, time
from Crypto.Util.number import isPrime

def create_key(username):
    tm = int(time.time())
    random.seed(int(hashlib.sha384(f'{os.urandom(1).hex()}{tm}{username}'.encode()).hexdigest(), 16))
    p = gen_prime(512)
    q = gen_prime(512)
    n = p * q
    e = 0x10001
    phi = (p-1)*(q-1)
    d = pow(e, -1, phi)
    return (n, e, p, q, d, phi)

def gen_prime(bits):
    while True:
        q = random.randint(2**(bits-1), 2**bits-1)
        p = 2 * q + 1
        if isPrime(p):
            return p