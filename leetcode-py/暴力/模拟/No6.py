
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        lenth = len(s)
        li = [[] for _ in range(numRows)]
        j = 0
        k = 0 # n>=2
        for i in range(lenth):

            if k != 0:
                li[k].append(s[i])
                k -= 1
            elif k == 0 and j is None:
                j = 0

            if j is not None and j <= (numRows-1):
                li[j].append(s[i])
                j += 1

            if j is not None and j == numRows:
                k = numRows - 2
                j = None
            
            
        return "".join("".join(li[i]) for i in range(numRows))
    
class Solution_2:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        lenth = len(s)
        li = [[] for _ in range(numRows)]
        j = 0
        flag = True
        for i in range(lenth):

            li[j].append(s[i])

            if j < (numRows-1) and flag == True: #这里不建议将条件和操作写一起
                j += 1

            elif j == (numRows-1) and flag == True:
                j -= 1
                flag =False

            elif j> 0 and flag == False:
                j -= 1

            elif j == 0 and flag == False:
                j += 1
                flag = True

        return "".join("".join(li[i]) for i in range(numRows))

if __name__ == "__main__":
    # li = [["this","is"],["a","test"]]
    # str = "".join("".join(li[i]) for i in range(2))
    # print(str)
    s = "PAYPALISHIRING"
    numRows = 3
    fun = Solution_2()
    outcome = fun.convert(s,numRows)
    print(outcome)



"""
("".join(li[i]) for i in range(2))
creates a generator object
如果你想查看生成器生成的值，需要对其进行迭代或者将其转换为列表

"""