class Solution:
    def intToRoman(self, num: int) -> str:
        outcome_str = []

        thousand = num // 1000
        if thousand:
            for _ in range(thousand):
                outcome_str.append("M")
        num = num % 1000

        hundred = num // 100
        if hundred >=5:
            if hundred == 9:
                outcome_str.append("CM")
            else:
                outcome_str.append("D")
                for _ in range(hundred-5):
                    outcome_str.append("C")
        elif hundred == 0:
            pass
        else:
            if hundred == 4:
                outcome_str.append("CD")
            else:
                for _ in range(hundred):
                    outcome_str.append("C")
        num = num % 100

        ten = num // 10
        if ten >= 5:
            if ten == 9:
                outcome_str.append("XC")
            else:
                outcome_str.append("L")
                for i in range(ten - 5):
                    outcome_str.append("X")
        elif ten == 0:
            pass
        else:
            if ten == 4:
                outcome_str.append("XL")
            else:
                for _ in range(ten):
                    outcome_str.append("X")
        num = num % 10

        units = num
        if units >= 5:
            if units == 9:
                outcome_str.append("IX")
            else:
                outcome_str.append("V")
                for _ in range(units - 5):
                    outcome_str.append("I")
        elif units == 0:
            pass
        else:
            if units == 4:
                outcome_str.append("IV")
            else:
                for _ in range(units):
                    outcome_str.append("I")
        return "".join(outcome_str)