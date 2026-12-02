import random
import secrets
import string

reset_token = "".join(random.choices(string.ascii_letters, k=32))
otp = random.randrange(100000, 999999)
api_key = "".join(random.sample(string.ascii_letters, 20))
session_id = random.getrandbits(128)
old_token = random.choice(words)
safe_token = secrets.choice(words)
