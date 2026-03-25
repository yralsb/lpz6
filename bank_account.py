from datetime import datetime

class BankAccount:


    def total_deposits(self):
        """Общая сумма всех пополнений """
        return sum(t['amount'] for t in self._transactions if t['type'] == "DEPOSIT")

    def total_withdrawals(self):
        """Общая сумма всех снятий """
        return sum(t['amount'] for t in self._transactions if t['type'] == "WITHDRAWAL")

    def average_transaction(self):
        """Средняя сумма операции """
        if not self._transactions: return 0
        total_sum = sum(t['amount'] for t in self._transactions)
        return total_sum / len(self._transactions)
    def __init__(self, account_number, owner, initial_balance=0, currency="RUB"):
        # Валидация данных [cite: 254-260]
        if not account_number or not isinstance(account_number, str):
            raise ValueError("Номер счета должен быть непустой строкой")
        if not owner or not isinstance(owner, str):
            raise ValueError("Имя владельца должно быть непустой строкой")
        if initial_balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным")

        def set_interest_rate(self, rate):
            """Устанавливает процентную ставку (например, 0.05 для 5%) """
            if rate < 0:
                print("Ставка не может быть отрицательной")
                return
            self._interest_rate = rate

        def add_interest(self):
            """Начисляет проценты на текущий остаток """
            interest = self._balance * self._interest_rate
            if interest > 0:
                self._balance += interest
                self._add_transaction("INTEREST", interest, f"Начисление процентов ({self._interest_rate * 100}%)")
                print(f"Начислено процентов: {interest} {self._currency}")

        # Приватные атрибуты [cite: 261-267]
        self._account_number = account_number
        self._owner = owner
        self._balance = initial_balance
        self._currency = currency
        self._transactions = []
        self._is_active = True

        if initial_balance > 0:
            self._add_transaction("DEPOSIT", initial_balance, "Начальный взнос")
        print(f" Счет {account_number} создан для {owner}")

    # Свойства для доступа (только чтение) [cite: 283-298]
    @property
    def balance(self): return self._balance
    @property
    def account_number(self): return self._account_number
    @property
    def owner(self): return self._owner
    @property
    def currency(self): return self._currency

    def _add_transaction(self, transaction_type, amount, description=""):
        transaction = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": transaction_type,
            "amount": amount,
            "balance_after": self._balance,
            "description": description
        }
        self._transactions.append(transaction)

    def deposit(self, amount, description=""):
        if not self._is_active: return False
        if amount <= 0: return False
        self._balance += amount
        self._add_transaction("DEPOSIT", amount, description)
        return True

    def withdraw(self, amount, description=""):
        if not self._is_active or amount <= 0 or amount > self._balance:
            return False
        self._balance -= amount
        self._add_transaction("WITHDRAWAL", amount, description)
        return True

    def transfer(self, to_account, amount, description=""):
        if not isinstance(to_account, BankAccount): return False
        if self.withdraw(amount, f"Перевод: {description}"):
            to_account.deposit(amount, f"Перевод от {self._owner}: {description}")
            return True
        return False

    def display_info(self):
        status = "Активен" if self._is_active else "Закрыт"
        print(f"\nСчет: {self._account_number} | Владелец: {self._owner} | Баланс: {self._balance} {self._currency} | Статус: {status}")

import json

 # Внутри класса BankAccount:
def save_to_file(self, filename):
    """Сохраняет данные счета в JSON файл """
    data = {
        "account_number": self._account_number,
        "owner": self._owner,
        "balance": self._balance,
        "currency": self._currency,
        "transactions": self._transactions,
        "is_active": self._is_active
    }
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print(f"Данные сохранены в файл {filename}")

@classmethod
def load_from_file(cls, filename):
    """Загружает данные счета из JSON файла """
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Создаем объект и восстанавливаем его состояние
    cc = cls(data['account_number'], data['owner'], 0, data['currency'])
    acc._balance = data['balance']
    acc._transactions = data['transactions']
    acc._is_active = data['is_active']
    return acc

class CreditAccount(BankAccount):
    def __init__(self, account_number, owner, initial_balance=0, currency="RUB", credit_limit=10000):
        super().__init__(account_number, owner, initial_balance, currency)
        self._credit_limit = credit_limit  # Лимит кредита

    def withdraw(self, amount, description=""):
        if not self._is_active or amount <= 0:
            return False

        # Проверка: баланс может стать отрицательным, но не ниже лимита
        if self._balance - amount < -self._credit_limit:
            print(f"Ошибка: Превышен кредитный лимит! Доступно: {self._balance + self._credit_limit}")
            return False

        self._balance -= amount
        self._add_transaction("WITHDRAWAL", amount, description)
        return True


class SavingsAccount(BankAccount):
    def withdraw(self, amount, description=""):
        # Проверяем, были ли снятия в текущем месяце
        current_month = datetime.now().strftime("%Y-%m")
        withdrawals_this_month = [
            t for t in self._transactions
            if t['type'] == "WITHDRAWAL" and t['date'].startswith(current_month)
        ]

        if len(withdrawals_this_month) >= 1:
            print("Ошибка: Со сберегательного счета можно снимать деньги не чаще 1 раза в месяц!")
            return False

        return super().withdraw(amount, description)

