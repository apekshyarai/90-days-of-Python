from contextlib import contextmanager


@contextmanager
def bank_account(balance):
    print("Account opened")

    account = {"balance": balance}

    try:
        yield account
    finally:
        print("Account closed")


with bank_account(100) as account:
    account["balance"] = account["balance"] + 50
    print(account["balance"])

    account["balance"] = account["balance"] - 25
    print(account["balance"])

    account["balance"] = account["balance"] + 100
    print(account["balance"])