import random

def process_transaction(tx):
    # simulate retry mechanism
    for _ in range(3):
        if random.random() > 0.3:
            tx.status = "SUCCESS"
            return tx

    tx.status = "FAILED"
    return tx
