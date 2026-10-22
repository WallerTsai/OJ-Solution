from typing import List
class ATM:

    MAPS = [20, 50, 100, 200, 500]

    def __init__(self):
        self.bank = {
            500:0,
            200:0,
            100:0,
            50:0,
            20:0
            }

    def deposit(self, banknotesCount: List[int]) -> None:
        for i,count in enumerate(banknotesCount):
            self.bank[self.MAPS[i]] += count

    def withdraw(self, amount: int) -> List[int]:
        res = {
            20:0,
            50:0,
            100:0,
            200:0,
            500:0
            }

        for i,count in self.bank.items():

            if count == 0:
                continue

            res[i] = min(count,amount // i)

            amount -= i * res[i]

        # 无法取
        if amount > 0:
            return [-1]

        # 更新atm
        for i , count in res.items():
            self.bank[i] -= count

        return list(res.values())   # 28ms
