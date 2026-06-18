class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        hour %= 12
        mi = minutes * 6
        ho = hour * 5 * 6

        p = mi / 360
        ho += p * 5 * 6

        ans = min(abs(ho - mi), 360 - abs(ho - mi))
        return ans