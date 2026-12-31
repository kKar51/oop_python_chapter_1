from abc import ABC, abstractmethod
import uuid
import math


class AccountFrozenError(Exception):
    pass


class AccountClosedError(Exception):
    pass


class InvalidOperationError(Exception):
    pass


class InsufficientFundsError(Exception):
    pass


class AbstractAccount(ABC):
    VALID_CURRENCY = ['RUB', 'USD', 'EUR', 'KZT', 'CNY']
    VALID_STATUS = ['active', 'closed', 'frozen']
    _registered_ids = set()

    def __init__(self, account_id, owner, balance, status):
        self._account_id = account_id
        self.owner = owner
        self._balance = balance
        self.status = status

    @property
    def balance(self):
        return self._balance

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUS:
            raise ValueError('Недопустимый статус аккаунта')

        self._status = value

    @property
    def account_id(self):
        return self._account_id

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def get_account_info(self):
        pass


class BankAccount(AbstractAccount):
    def __init__(
        self, owner, account_id=None, balance=0, status='active', currency='RUB'
    ):
        if account_id is None:
            account_id = f'{uuid.uuid4().int % 100_000_000:08d}'

        super().__init__(account_id, owner, balance, status)
        self.currency = currency

        self._validate_data()
        self._registered_ids.add(self.account_id)

    @staticmethod
    def _is_valid_number(value):
        return (
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and math.isfinite(value)
        )

    def _validate_data(self):
        if self.currency not in self.VALID_CURRENCY:
            raise ValueError('Недопустимая валюта')

        if not self._is_valid_number(self._balance) or self._balance < 0:
            raise ValueError('Некорректное значение баланса')

        if (
            not isinstance(self.account_id, str)
            or len(self.account_id) != 8
            or not self.account_id.isdigit()
            or not self.account_id.isascii()
        ):
            raise ValueError('Некорректный номер счёта')

        if self.account_id in self._registered_ids:
            raise ValueError('Данный номер счёта уже существует')

    def _validate_amount(self, amount):
        if not self._is_valid_number(amount) or amount <= 0:
            raise InvalidOperationError('Недопустимая сумма снятия или пополнения')

    def _check_status(self):
        if self.status == 'frozen':
            raise AccountFrozenError('Аккаунт заморожен')
        elif self.status == 'closed':
            raise AccountClosedError('Аккаунт закрыт')

    def deposit(self, amount):
        self._check_status()
        self._validate_amount(amount)
        self._balance += amount

    def withdraw(self, amount):
        self._check_status()
        self._validate_amount(amount)

        if self._balance < amount:
            raise InsufficientFundsError('Недостаточно средств')

        self._balance -= amount

    def get_account_info(self):
        return {
            'account_type': type(self).__name__,
            'owner': self.owner,
            'account_id': self.account_id,
            'status': self.status,
            'balance': self._balance,
            'currency': self.currency,
        }

    def __str__(self):
        return (
            f"Тип счёта: {type(self).__name__}\n"
            f"Клиент: {self.owner}\n"
            f"Последние 4 цифры счёта: ****{self.account_id[-4:]}\n"
            f"Статус счёта: {self.status}\n"
            f"Баланс и валюта: {self._balance:.2f} {self.currency}"
        )
