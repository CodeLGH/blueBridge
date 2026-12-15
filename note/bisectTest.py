# @Time : 2026 2026/12/9 19:54
from bisect import bisect

# 关于bisect库, 要求是单调不减的数组
# bisect(arr, val)能返回第一个大于等于val的值的坐标
arr = [1, 9, 9, 9, 200]

print(bisect(arr, 9))