# @Time : 2026 2026/12/7 20:02
#  给定一个整数数组 nums 和一个整数目标值 target
#  请你在该数组中找出 和为目标值 target 的那 两个 整数，并返回它们的数组下标。
#
#  你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。
#
#   输入：nums = [2,7,11,15], target = 9
#   输出：[0,1]
#   解释：因为 nums[0] + nums[1] == 9 ，返回 [0, 1]



# 暴力
def solution(list2, target):
    for i in range(len(list2)):
        for j in range(len(list2)):
            if list2[i] + list2[j] == target and i != j:
                return [i, j]

# 哈希思想
def solution2(list2, target):

    # 存放出现过的 数字-下标对
    # 字典基于哈希
    d = {}

    for idx, val in enumerate(list2):
        # 由于字典基于哈希, 因此查找很快, 只需要O(1)的时间复杂度
        if d.get(target - val) is not None:
            # 等价于 if target-val in d
            return [idx, d[target - val]]

        d[val] = idx

