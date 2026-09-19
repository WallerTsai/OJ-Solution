# 情况无非两种： 在矩形中离 圆心 最近的点要么在角点，要么在边上，这个暂且称 目标点(x, y)
# 题目等价于判断 目标点离圆心的距离 <= 圆的半径
# 公式就是 (x - x_center) ** 2 + (y - y_center) ** 2 <= r ** 2
# 问题变成了怎么找到那个 目标点
# 两坐标系独立，可以独立讨论
# 我们需要 min(abs(x - x_center))
# 结合 x1 <= x <= x2, 显然三种情况
# if x1 <= x_center <= x2 : min(abs(x - x_center)) = 0
# if x_center < x1 : min(abs(x - x_center)) = x1 - x_center
# if x_center > x2 : min(abs(x - x_center)) = x_center - x2


class Solution:
    def checkOverlap(self, radius: int, xCenter: int, yCenter: int, x1: int, y1: int, x2: int, y2: int) -> bool:
        x = 0
        if xCenter < x1:
            x = x1 - xCenter
        elif xCenter > x2:
            x = xCenter -x2

        y = 0
        if yCenter < y1:
            y = y1 - yCenter
        elif yCenter > y2:
            y = yCenter - y2

        return pow(x, 2) + pow(y, 2) <= pow(radius, 2) 




    