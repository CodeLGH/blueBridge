# @Time : 2026 2026/12/5 23:16
# 给定一个只包括 '('，')'，'{'，'}'，'['，']' 的字符串 s ，判断字符串是否有效。
#
#  有效字符串需满足：
#
#  左括号必须用相同类型的右括号闭合。
#  左括号必须以正确的顺序闭合。
#  每个右括号都有一个对应的相同类型的左括号。
#
#  示例 1：
#
#  输入：s = "()"
#
#  输出：true

def isValid(str):

    # 初步判断
    if len(str) % 2 != 0:
        return False

    # 键值对查找速率快
    dict1 = {')' : '(', ']': '[', '}': '{'}

    # 栈
    ans = []

    for idx, val in enumerate(str):
        # 如果是左括号直接进栈空间
        if val in "([{":
            ans.append(val)
        else:
            # 如果栈顶不为空且该元素为配对的右括号, 则删除栈顶
            if ans and ans[-1] == dict1[val]:
                ans.pop()
                continue
            # 此处return False可能由于
            # 在没有出现左括号的情况下先出现了右括号(栈顶为空的时候)
            # 该处的右括号与栈顶的左括号不配对
            return False

    # 如果都是可以配对的括号, 最后的ans长度应该为0,
    return not ans

print(isValid("({[]()})"))