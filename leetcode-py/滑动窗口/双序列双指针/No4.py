from typing import List

# class Solution_1:
#     def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
#         nums1.extend(nums2)
#         nums1.sort()
#         lenth = len(nums1)
#         if lenth % 2 != 0:
#             outcome = nums1[lenth//2]
#         else:
#             outcome = (nums1[lenth//2] + nums1[lenth//2 -1]) /2

#         return outcome

# class Solution_2:
# #方法2
#     def partition(self,list:list,left:int,right:int)->int:
#         tmp = list[left]
#         while left<right:
#             while left<right and list[right] >= tmp:    
#                 right -= 1                              
#             list[left] = list[right]                    
#             while left<right and list[left] <= tmp:     
#                 left += 1                               
#             list[right] = list[left]                    
#         list[left] = tmp                                
#         return left

#     def quick_sort(self,list:list,left:int,right:int):
#         if left<right:
#             mid = self.partition(list,left,right)
#             self.quick_sort(list,left,mid-1)                 
#             self.quick_sort(list,mid+1,right)  
#         return list              
# #以上为快排函数

#     def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
#         nums1.extend(nums2)
#         lenth = len(nums1)
#         nums1 = self.quick_sort(nums1,0,lenth-1)
#         if lenth % 2 != 0:
#             outcome = nums1[lenth//2]
#         else:
#             outcome = (nums1[lenth//2] + nums1[lenth//2 -1]) /2
#         return outcome
    
#     #发现快排速度不如sort()
#     # 快速排序是一种常用的排序算法，特别适用于未排序的数据集。
#     # 它的时间复杂度在平均情况下为 O(nlogn)，
#     # 但对于已经排序的列表或几乎排序好的列表，
#     # 其性能可能不如其他专门的算法（如归并排序的归并步骤）。
#     # 然而，当合并两个已经排序的列表时，快速排序通常不是最优选择。

#     # 为什么快速排序不是最佳选择:
#     # 1.已经排序的数据： 如果两个列表已经是排序好的，快速排序的优势不明显。
#     # 快速排序的最佳性能通常出现在随机无序的数据集上，而对于已经排序的数据，
#     # 它可能会浪费不必要的时间进行排序。
#     # 2.合并的复杂性： 快速排序需要对整个数据集进行排序，
#     # 而在已排序的情况下，合并两个已排序列表的操作可以直接利用现有的顺序。
#     # 使用快速排序会增加不必要的计算开销。

class Solution_3:
    # 对于两个已排序的列表， 直接使用归并操作将它们合并
    # 成一个排序好的列表是最优解，其时间复杂度为 O(n+m)
    # 如果选择使用 extend() + sort(), 
    # 它会稍微慢一些，因为总时间复杂度为 O((n+m)log(n+m))
    # 不过，Python 的 sort() 方法非常高效，通常对实际应用的表现也非常好
    def merge_sorted_lists(self,list1, list2):
        merged_list = []
        i, j = 0, 0
        # 合并两个列表
        while i < len(list1) and j < len(list2):
            if list1[i] <= list2[j]:
                merged_list.append(list1[i])
                i += 1
            else:
                merged_list.append(list2[j])
                j += 1
        # 处理剩余元素
        while i < len(list1):
            merged_list.append(list1[i])
            i += 1
        while j < len(list2):
            merged_list.append(list2[j])
            j += 1
        return merged_list

    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums1 = self.merge_sorted_lists(nums1,nums2)
        lenth = len(nums1)
        if lenth % 2 != 0:
            outcome = nums1[lenth//2]
        else:
            outcome = (nums1[lenth//2] + nums1[lenth//2 -1]) /2

        return outcome




if __name__ == "__main__":
    nums1 = [1,3]
    nums2 = [2]
    a = Solution_2()
    a.findMedianSortedArrays(nums1,nums2)