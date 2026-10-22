class Solution:
    def string_to_list(self,s):
        result = []
        for char in s:
            found = False
            # 检查字符是否已经在结果列表中
            for item in result:
                if item[0] == char:
                    item[1] += 1
                    found = True
                    break
            # 如果字符不在列表中，添加新的元素
            if not found:
                result.append([char, 1])
        return result
    
    def string_to_ordered_list(self,s):
        result = []
        for char in s:
            # 如果最后一个字符与当前字符相同，增加计数
            if result and result[-1][0] == char:
                result[-1][1] += 1
            else:
                # 否则添加新字符及初始计数1
                result.append([char, 1])
        return result

    def isMatch(self, s: str, p: str) -> bool:
        #将s转换成二元数组
        list_s = self.string_to_ordered_list(s)
        i,k,lenth_list,lenth_p = 0,0,len(list_s),len(p)
        while k < lenth_p and i < lenth_list:
            if p[k] == "*":
                k+=1
                continue #跳出这一次循环
            if p[k] == list_s[i][0] or p[k] == ".":
                m = 1
                if  p[k] == "." and k+1<lenth_p and p[k+1] == "*":
                    if k+2<lenth_p:
                        for n in p[k+2:]:
                            if n not in s:
                                return False
                        return True
                    else:
                        return True

                if list_s[i][1] != 1:
                    for l in range(list_s[i][1]-1):
                        if k+l+1<lenth_p and p[k+l+1] in (p[k], "."):
                            m += 1
                        elif k+l+1<lenth_p and p[k+l+1] =="*":
                            m = list_s[i][1]
                            break
                        else:
                            return False
                k += m
                i += 1
            else:
                if k+1<lenth_p and p[k+1] == "*":
                    k += 2
                    # i += 1
                else:
                    return False
        return True if i == lenth_list and k == lenth_p else False
    """屎山"""

                




if __name__ == "__main__":
    fun = Solution()
    # a = "aabbc"
    # outcome = fun.string_to_list(a)
    # print(len(outcome))

    # for k in "aabbc":
    #     print(k)
    #     k += 1
    # k = 1
    # if k not in [1,2,3]:
    #     print (k)
    # s = "aa"
    # p = "a"
    # s = "aa"
    # p = "a*"
    # s = "ab"
    # p = ".*"
    s = "aab"
    p = "c*a*b"
    # s ="mississippi"
    # p ="mis*is*ip*."
    # s ="mississippi"
    # p ="mis*is*p*."
    print(fun.isMatch(s,p))


