class PaperBroker:
    def __init__(self, balance=1000):
        self.balance = balance
        self.position = 0

    def buy(self, price):
        self.position = self.balance / price
        self.balance = 0

    def sell(self, price):
        self.balance = self.position * price
        self.position = 0

    def equity(self, price):
        return self.balance + self.position * price