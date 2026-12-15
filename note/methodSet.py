# set()方法, 返回值为set类型, 为不重复元素集  参数为一个可迭代对象, 最多只能是一个
a = set("hello")
b = set([1,2,1]) # 此处不能直接输入数字, 要可迭代对象
print(type(a))

print(a)
print(b)

# print(a[0]) set()类型不支持下标访问

# 可以访问是否含有某种元素, 若含有便只有一个, 因为set为不重复元素集
print(2 in b)

# 获取set长度
print(len(a))


# 也可以通过add()方法加入不同类型的元素
a.add(3)
print(a)


# 不能让set中的单个元素类型为list
# c = set([[1,2], [1,2]])
#
# print(c)



# 取出set()中的元素
b = set([1, 2, 1])
print(b)
print(b.pop())

print(b)