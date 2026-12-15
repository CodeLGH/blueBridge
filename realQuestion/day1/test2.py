from fractions import Fraction
  # 在平面直角坐标系 中，两点可以确定—条直线。
  # 如果有多点在—条直线上，那么这些点中任意两点确定的直线是同一条。
  # 给定平面上2×3个整点(x，y)| 0 ≤x<2，0≤y<3，c ∈ Z，y ∈ Z，
  # 即横坐标是0到1(包含0和1)之间的整数、纵坐标是0到2(包含0和2)之间的整数的点。这些点—共确定了11条不同的直线。
  #
  # 给定平面上20 x 21个整点，(x，y)|0≤x<20，0≤y<21，x ∈ Z，y ∈ Z
  # 即横坐标是0到19(包含0和19)之间的整数、纵坐标是0到20(包含0和20)之间的整数的点。
  # 请问这些点—共确定了多少条不同的直线

def method() :
    lineList = []

    for x1 in range(0, 20):
        for y1 in range(0, 21):
            for x2 in range(0, 20):
                for y2 in range(0, 21):
                    if x1 == x2:
                        continue
                    k = (y2 - y1) / (x2 - x1)
                    b = y1 - k*x1
                    if [k, b] not in lineList:
                        lineList.append([k, b])

    print(len(lineList))


def method1() :
    pointArr = []
    lineArr = set()
    for x in range(20):
        for y in range(21):
            pointArr.append((x, y))

    for point1 in pointArr:
        for point2 in pointArr:
            if point1[0] == point2[0]:
                continue
            k = (point2[1] - point1[1]) / (point2[0] - point1[0])
            b = point1[1] - k * point1[0]
            lineArr.add((k, b))

            # 用in判断会非常耗时
            # if [k, b] not in lineArr:
            #     lineArr.append([k, b])

    print(len(lineArr) + 20)


def method2():

    pointArr = []
    lineArr = set()

    for x in range(20):
        for y in range(21):
            pointArr.append((x, y))


    for index1 in range(len(pointArr)):
        # 此处第二个点的初始值可以写成index1 + 1, 以此简便匀速
        for index2 in range(index1 + 1, len(pointArr)):
            # 防止出现垂直于x轴的线导致接下来报错分母为0
            if pointArr[index1][0] == pointArr[index2][0]:
                continue

            # 此处关键在于除法运算, 用fraction能保持精度, 若不用fraction可能导致精度缺失以至于每组的kb不一样, 会多记录几组直线
            k = Fraction((pointArr[index2][1]- pointArr[index1][1]), (pointArr[index2][0] - pointArr[index1][0]))
            # k = (pointArr[index2][1] - pointArr[index1][1]) / (pointArr[index2][0] - pointArr[index1][0])
            b = pointArr[index1][1] - k * pointArr[index1][0]
            lineArr.add((k, b))

    # 有20条斜率不存在的垂直于x轴的线
    print(len(lineArr) + 20)


method2()