from typing import List

# class Solution:
#     def findSubstring(self, s: str, words: List[str]) -> List[int]:
#         res = []
#         path = []
#         length = len(s)
#         split_length = len(words[0])

#         #  s_list = [s[i:i+split_length] for i in range(0,length,split_length)]
#         index_firststr = 0
#         for i in range(0,length,split_length):
#             path.append(s[i:i+split_length])
#             if len(path) == len(words):
#                 if sorted(path) == sorted(words):
#                     res.append(index_firststr)

#                 index_firststr += split_length
#                 path = path[1:]

#         return res    #审题不清晰


class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        res = []
        s_length = len(s)
        w_length = len(words)
        split_length = len(words[0])

        title_tuple = tuple([words[i][0] for i in range(w_length)])
        for index in range(s_length):
            if s[index] in title_tuple and s[index:index + split_length] in words:
                test_list = [s[i:i+split_length] for i in range(index,index+w_length*split_length,split_length)]
                if sorted(test_list) == sorted(words):
                    res.append(index)

        return res


class Solution:
    #滑动窗口
    #来自leetcode不知名大佬
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        from collections import Counter

        if not s or not words:
            return []

        one_word = len(words[0])
        word_num = len(words)
        n = len(s)
        
        if n < one_word:
            return []

        words = Counter(words)                          #统计需要匹配的单词和其频率 得到words哈希表
        res = []

        for i in range(0, one_word):    
            cur_cnt = 0                                 #滑动窗口的单词总数
            left = i                                    #滑动窗口的左边界
            right = i                                   #滑动窗口的右边界
            cur_Counter = Counter()                     #统计滑动窗口内的单词和其频率，得到滑动窗口哈希表
            while right + one_word <= n:                #只要滑动窗口右移不超过字符串长度，就一直可以右移
                w = s[right:right + one_word]           #截取一个单词 待判定
                right += one_word                       #滑动窗口右边界右移一个单词的长度
                if w not in words:                      #截取的单词根本不在需要匹配的words中
                    left = right                        #滑动窗口左边界右移同一个单词的长度，即窗口收缩
                    cur_Counter.clear()                 #滑动窗口的统计哈希表清零
                    cur_cnt = 0                         #滑动窗口的单词数清零
                else:
                    cur_Counter[w] += 1                 #截取的单词在在需要匹配的words中，滑动窗口哈希表对应单词频率+1
                    cur_cnt += 1                        #滑动窗口单词数量+1
                    while cur_Counter[w] > words[w]:    #截取的单词是需要匹配的words 但是数量过多
                        left_w = s[left:left+one_word]  #滑动窗口左边界截取一个单词
                        left += one_word                #滑动窗口左边界右移一个单词的长度，即窗口收缩
                        cur_Counter[left_w] -= 1        #滑动窗口中该截取的单词的频率-1
                        cur_cnt -= 1                    #滑动窗口单词总数-1
                    if cur_cnt == word_num :            #滑动窗口单词总数=需要匹配的单词总数，说明全部匹配成功
                        res.append(left)                #将此时滑动窗口左边界的下标加入结果集中
        return res



if __name__ == "__main__":
    fun = Solution()
    s ="barfoothefoobarman"
    words =["foo","bar"]
    outcome = fun.findSubstring(s,words)
    print(outcome)

