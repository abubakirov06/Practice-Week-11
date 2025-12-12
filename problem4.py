def withdraw_funds(account, amount):
    current_balance = account['balance']
    limit = account['limit']
    if not isinstance(amount, float) and not isinstance(amount, int):
        raise ValueError ('Invalid amount')
    if amount < 0:
        raise ValueError ('Invalid amount')
    
    new_balance = current_balance - amount
    if new_balance >= 0:
        account['balance'] = new_balance
    if new_balance < 0 and new_balance >= limit:
        account['balance'] = new_balance
        raise UserWarning('Overdraft used')
    if new_balance < limit:
        raise ValueError("Overdraft limit exceeded")
    
my_account = {'balance': 50.0, 'limit': -100.0}
attempts = [40, 60, 200] 
print()
for trial in attempts:
    print(f"Attempting to withdraw ${trial}...")
    try:
        withdraw_funds(my_account, trial)
    except UserWarning as e:
        print(f"Alert: {e}. Balance is {my_account['balance']}")
        print('Transaction completed with warning.')
    except ValueError as e:
        print(f"Transaction Failed: {e}")
    else:
        print('Transaction successful.')
    finally:
        print(f"Current Balance: {my_account['balance']}\n")

