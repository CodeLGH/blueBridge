list1 = [[4,6],[4,5],[2,3],[6,7]]
list2 = [[4,6],[4,5],[2,3],[6,7]]

# sort() reverse默认为False 即升序排序, 排序会保证稳定, 数组内元素尽量保持相对位置

# 根据第一个元素进行升序排序
list1.sort(reverse=False, key=lambda x : x[0])
print(list1)

# 根据第一个和第二个元素升序排序, 优先对比第一个, 第一个相等对比第二个
list2.sort(reverse=False, key=lambda x : (x[0], x[1]))
print(list2)

# 也可以通过加负号的行为更改排序逻辑
    # 以下这两种写法等价
    # people.sort(reverse=False, key=lambda x : (-x[0], x[1]))
    # people.sort(reverse=True, key=lambda x:(x[0] , -x[1]))
# 这两者都是以第一个元素的降序排序, 按照第二个元素升序排序

list3 = [1,2,3,4,5]

# enumerate关键字在循环中可以获取到索引和该索引对应下的值
for idx, value in enumerate(list3):
    print(idx, ":", value)

