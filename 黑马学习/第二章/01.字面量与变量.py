# 字面量的写法

print(100)

print(3.14)

print("Hello, World!")

print(True)

print(False)

print(None)

print("---------------")

print(True + 1)  # True 在 Python 中被当做 1 来处理
print(False + 1)  # False 在 Python 中被当做 0 来处理

# 变量 ---> 用来存储数据的容器
num = 10001.1
print(num)

num = num + 0.9
print(num)

num = "OK"
print(num)

num = True
print(num)

# 课程基础播放量为：20.7万
# 每月新增播放量为：50万
# 请输出未来两个月每个月的播放总量？
base_play = 20.7
new_play = 50
month1_play = base_play + new_play
month2_play = month1_play + new_play
print("第一个月的播放总量为：", month1_play, "万")
print("第二个月的播放总量为：", month2_play, "万")

# 标识符
tuer = 1
# True = 2  # 错误，True 是 Python 中的保留字，不能用作变量名

# 交互两个变量的值
a = 10
b = 20
print("交换前：a =", a, "b =", b)
temp = a  # 将 a 的值暂存到 temp 中
a = b  # 将 b 的值赋给 a
b = temp  # 将 temp 中的值赋给 b
print("交换后：a =", a, "b =", b)

a = 100
b = 200
c = 300
print("交换前：a =", a, "b =", b, "c =", c)
c, a, b = a, b, c  # 同时交换三个变量的值
print("交换后：a =", a, "b =", b, "c =", c)