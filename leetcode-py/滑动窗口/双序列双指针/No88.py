from typing import List

class Solution_1:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        i,j = 0,0

        while i <= m and j < n:
            if nums1[i] <= nums2[j] and nums1[i] != 0:
                i += 1
            else:
                temt = m
                while temt >= i+1:
                    nums1[temt] = nums1[temt-1]
                    temt -= 1
                nums1[i] = nums2[j]
                m += 1
                j += 1
    ###nums1 =[-1,0,0,3,3,3,0,0,0]报错,主要是对0的位置判断

class Solution_2:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        i,j = 0,0

        while i <= m and j < n:
            if nums1[i] <= nums2[j] and (nums1[i] != 0 or i!=m) :
                i += 1
            else:
                temt = m
                while temt >= i+1:
                    nums1[temt] = nums1[temt-1]
                    temt -= 1
                nums1[i] = nums2[j]
                m += 1
                j += 1

if __name__ == "__main__":
    nums1 =[1,2,3,0,0,0]
    m =3
    nums2 =[2,5,6]
    n =3
    fun = Solution_2()
    fun.merge(nums1,m,nums2,n)
    print(nums1)