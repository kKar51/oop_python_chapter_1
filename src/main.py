from bank_account import BankAccount


def main():
    account = BankAccount('Евгений', balance=34203)

    print('Счёт создан\n')
    print(account)

    account.deposit(2391)
    print('После пополнения\n')
    print(account)

    account.withdraw(34203)
    print('После снятия\n')
    print(account)


if __name__ == '__main__':
    main()
