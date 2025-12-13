def perform_atomic_transfer(accounts, sender, receiver, amount):
    if sender not in accounts:
        raise KeyError('Sender not found')
    sender_balance = accounts[sender]
    if sender_balance < amount:
        raise ValueError('Insufficient Funds')
    sender_balance = sender_balance - amount
    accounts[sender] = sender_balance
    print(f"-> Withdrew ${amount} from {sender}")
    try:
        accounts[receiver] += amount
    
    except KeyError:
        accounts[sender] += amount
        print(f"   [!] Transaction failed: \"Receiver '{receiver}' not found.\"")
        print(f"   [!] Rolling back: Refunding ${amount} to {sender}.")
        raise
    else:
        return True
    
bank_db = {"Alice": 100.0, "Bob": 50.0}
amounts = [30.0, 20.0, 90.0]
senders = ["Alice", "Alice", "Bob"]
receivers = ["Bob", "Charlie", "Alice"]
test_titles = [
    "Successful Transfer",
    "Failed Transfer (Bad Receiver)",
    "Insufficient Funds"
]

for i in range(3):
    print(f"\n--- Test {i+1}: {test_titles[i]} ---")
    try:
        sender = senders[i]
        receiver = receivers[i]
        amount = amounts[i]
        perform_atomic_transfer(bank_db, sender, receiver, amount)
    except KeyError:

        print(f"Main Error Handler: \"Receiver '{receiver}' not found.\"")
        print(f"Current State: {bank_db}")
    except ValueError as e:
        print(f"Main Error Handler: Sender '{sender}' has insufficient funds.")
    else:
        print(f"-> Deposited ${amount} to {receiver}.")
        print("Transfer Complete.")
        print(f"Current State: {bank_db}")