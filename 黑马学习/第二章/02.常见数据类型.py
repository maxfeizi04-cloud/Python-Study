# 常见数据类型
print(type("hello"))  # 字符串类型
print(type(100))  # 整数类型
print(type(3.14))  # 浮点数类型
print(type(True))  # 布尔类型
print(type(False))  # 布尔类型
print(type(None))  # None 类型，表示没有值


num = -12
print(type(num))  # 整数类型
print(isinstance(num, int))  # 判断 num 是否是整数类型



str1 = "Hello, World!"
print(type(str1))  # 字符串类型
str2 = 'Python is great!'
print(type(str2))  # 字符串类型
str3 = """This is a multi-line string."""
print(str3)
print(type(str3))  # 字符串类型
str4 = '''Another multi-line string.'''
print(type(str4))  # 字符串类型

print("Hello, " + "World!")  # 字符串拼接
print("Hello, " * 3)  # 字符串重复

name = "肥子"
age = 18
specialty = "机械"
interest = "Python、AI"
print("大家好，我是" + name + "，今年" + str(age) + "岁，专业是" + specialty + "，兴趣爱好是" + interest + "。")

name = "杨"
print(f"大家好,我是{name}，今年{age}岁，专业是{specialty}，兴趣爱好是{interest}。")  # f-string 格式化字符串
