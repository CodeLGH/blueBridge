# @Time : 2026 2026/12/4 13:07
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



def isValid(s: str) -> bool:

    # 初步判断是否合规, 合规的括号组应该为双数
    if len(s) % 2 != 0:
        return False

    # 设置三组括号元组, 方便后面判断
    small = ('(', ')')
    medium = ('[', ']')
    large = ('{', '}')

    # 将字符串转换为列表
    list1 = list(s)
    # 模拟栈空间
    ans = []
    # 统计删除元素的数量
    delCount = 0

    for idx, val in enumerate(list1):
        # 如果列表第一个元素为反括号肯定错
        if idx == 0 and (val == ')' or val == ']' or val == '}'):
            return False
        # 加入栈空间
        ans.append(val)
        # 如果当前在栈空间只有一个元素, 就不进行接下来的判断, 以防空指针
        if idx - delCount == 0:
            continue
        # if (val, list1[idx - 1]) == small or (val, list1[idx - 1]) == medium or (val, list1[idx - 1]) == large:

        # 进行判断 注意此处要先写
        # ans[idx - 1 -delCount], ans[idx - delCount]
        # 即 先加入ans的元素跟第二个加入ans的元素
        # 因为元组中顺序是开括号在前, 闭括号在后, 如果顺序反了判断的结果为False
        # idx - 1 -delCount 保持相对静止, 每次都是用ans中第二新鲜的元素和第一新鲜的元素对比
        if (ans[idx - 1 - delCount], ans[idx - delCount]) == small or (ans[idx - 1 - delCount], ans[idx - delCount]) == medium or (ans[idx - 1 - delCount], ans[idx - delCount]) == large:

            # 若成功配对则删除该对括号
            del ans[idx - delCount]
            del ans[idx - 1 - delCount]

            # 动态更新delCount
            delCount += 2

    # 若所有括号都可以正确配对, 则成对括号会被删完, len(ans) == 0 返回true
    return len(ans) == 0

# 简洁版: 即经典栈空间思路
def isValidEasy(s):

    if len(s) % 2 != 0:
        return False


    # 字典只能键查找值 '键' : '值'
    dict1 = {')': '(', ']': '[', '}': '{'}
    list1 = list(s)
    ans = []

    for idx, val in enumerate(list1):
        # 如果是左括号就进栈
        if val in "([{":
            ans.append(val)
        else:
            # 如果是右括号就和栈顶配对, 要求栈空间顶部不为空, 且栈顶为能配对的值
            # if ans 就是判断是否为空栈空间, 空列表为False
            if ans and ans[-1] == dict1[val]:
                ans.pop()
                continue

            # 此处返回false有两种可能性
            # 1. 栈是空的, 说明第一个元素就是右括号
            # 2. 栈顶的值和val不配对
            return False

   # ans为空为false not ans 即为true
    return not ans

