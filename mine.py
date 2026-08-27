#!/usr/bin/env python3
import time
import random
import hashlib
import os

WALLET = "0x0D09886Ffe75B7302315EA10386aF4D18e814446"

COIN = "FAKECOIN"
TOTAL = 0.0
HASHES = 0

print("=" * 60)
print("        FAKE CRYPTOCURRENCY MINER")
print("=" * 60)
print(f"Wallet : {WALLET}")
print(f"Coin   : {COIN}")
print("Pool   : simulated.local")
print("=" * 60)
print()

while True:
    # Giả lập việc thực hiện hash
    nonce = random.randint(0, 2**32 - 1)
    data = f"{WALLET}:{nonce}:{time.time_ns()}".encode()

    digest = hashlib.sha256(data).hexdigest()

    # Giả lập hashrate
    hashes = random.randint(850, 1250)
    HASHES += hashes

    # Giả lập phần thưởng
    reward = random.uniform(0.00001, 0.00005)
    TOTAL += reward

    print(
        f"\r[MINING] "
        f"Hashrate: {hashes:4d} H/s | "
        f"Hashes: {HASHES:9d} | "
        f"Balance: {TOTAL:.8f} {COIN} | "
        f"Wallet: {WALLET[:10]}...",
        end="",
        flush=True
    )

    time.sleep(1)
