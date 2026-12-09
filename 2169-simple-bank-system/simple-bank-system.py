class Bank:

    def __init__(self, balance: list[int]):
        self.balance = balance

    def is_valid(self, account):
        return 1 <= account <= len(self.balance)

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if  self.is_valid( account1) and self.is_valid( account2):
            if money>=0 and self.balance[account1 - 1] >= money:
                self.balance[account1 - 1]-= money
                self.balance[account2 - 1]+=money
                return True
        return False

    def deposit(self, account: int, money: int) -> bool:
        if  self.is_valid( account) and money >= 0:
            self.balance[account - 1]+=money
            return True
        return False

    def withdraw(self, account: int, money: int) -> bool:
        if  self.is_valid( account) and money >= 0:
            if self.balance[account - 1] >= money:

                self.balance[account - 1]-= money
                
                return True
            
        return False



# Your Bank object will be instantiated and called as such:
# obj = Bank(balance)
# param_1 = obj.transfer(account1,account2,money)
# param_2 = obj.deposit(account,money)
# param_3 = obj.withdraw(account,money)