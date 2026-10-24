import datetime


def calc_dt(date: str) -> datetime.datetime:
    return datetime.datetime.strptime(date, '%m-%d')  # 默认是 1900 年（平年）

class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        left = calc_dt(max(arriveAlice, arriveBob))  # 直接比较字符串再计算
        right = calc_dt(min(leaveAlice, leaveBob))
        return max((right - left).days + 1, 0)  # 答案不能为负数