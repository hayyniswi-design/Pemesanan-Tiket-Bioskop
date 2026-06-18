def process_payment(total, amount):
    if amount >= total:
        return True, amount - total
    return False, 0