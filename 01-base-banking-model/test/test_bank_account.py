from src.bank_account import BankAccount, AccountFrozenError


def test_create_accounts():
    frozen_account = BankAccount('Вадим', balance=1200, status='frozen')
    frozen_info = frozen_account.get_account_info()

    assert frozen_info['status'] == 'frozen'
    assert frozen_info['balance'] == 1200

    active_account = BankAccount('Алексей', balance=23674)
    active_info = active_account.get_account_info()

    assert active_info['status'] == 'active'
    assert active_info['balance'] == 23674


def test_frozen_account():
    frozen_account = BankAccount('Алексей', balance=23674, status='frozen')

    try:
        frozen_account.deposit(3000)
    except AccountFrozenError:
        print('Аккаунт заморожен')
    else:
        raise AssertionError('Удалось пополнить счёт')

    assert frozen_account.get_account_info()['balance'] == 23674

    try:
        frozen_account.withdraw(1000)
    except AccountFrozenError:
        print('Аккаунт заморожен')
    else:
        raise AssertionError('Удалось снять со счёта')

    assert frozen_account.get_account_info()['balance'] == 23674


def test_valid_operations():
    active_account = BankAccount('Егор', balance=1455)

    active_account.deposit(500)
    assert active_account.get_account_info()['balance'] == 1955

    active_account.withdraw(300)
    assert active_account.get_account_info()['balance'] == 1655


if __name__ == '__main__':
    test_create_accounts()
    print('Тест для создания счетов пройден')

    test_frozen_account()
    print('Тест замороженного счёта пройден')

    test_valid_operations()
    print('Тест банковских операций пройден')
