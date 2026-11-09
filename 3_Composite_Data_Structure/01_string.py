# + 字符串的拼接
# 类似于算术运算符中的加号 print（1+1）
print("a" + "b") #ab

st1="美女"
st2="你好呀"
st3="!"
print(st1 + st2 + st3) #美女你好呀！

#字符串的重复
print("你好"*3)
print("1")
print("-"*10)
print("2")

#成员运算符（in/not in）,判断存不存在
myname = "yanfang"
print("y" in myname)
print("yan" in myname)
print("yan" not in myname)
print("i" not in myname)

#索引(下标)
name = "fangyan"
#从左往右，从0开始
print(name[0])
print(name[1])
print(name[2])
print(name[3])
#print(name[7])#超出下标范围会报错
#从右往左，从-1开始
print(name[-1])
print(name[-2])
print(name[-3])

#切片
# 作用：像“剪刀”一样，从字符串中截取一段内容，返回新字符串
# 切片：字符串［起始索引：结束索引：步长］
thestring = "nihaowojiaofangyan"
print(thestring[:])  #全输出
print(thestring[1:])  #开始的会输出
print(thestring[:5:])  #结束的不会输出
print(thestring[1:5])  #包前不包后
#指定步长
#正数：从左往右
print(thestring[::5])
#负数：从右往左
print(thestring[::-1])



#制表符\t
print("fangyan")
print("\tfangyan") #类似缩进

#换行符\n
print("fang\nyan")

#单个反斜杠，用两个\\表示一个\
print("D:\\toolsl\\Python")

#引号
print("fang\"yan") #想字符串里用和外面一样的引号时，要在前面加\来防止混淆

#原始字符串r，(raw)
print(r"fang\tyan") #常用于路径，这样就不用老用\\替代\了


#格式化字符串，f-string
name = "fangyan"
age = 23
#基本用法
print("我的名字是：", name, "，我的年龄是：", age, sep="")
print(f"我的名字是：{name}，我的年龄是：{age}") #效果是一样的，更高效直观
#支持表达式
n1 = 2
n2 = 3
print(f"{n1} * {n2} = {n1*n2}")
print(f"n1的类型是{type(n1)}")


# 数字格式化
# 整数：可以设定最小宽度，并且补零
studentnum = 1
print(f"我的学号是：{studentnum:8}") # 设置最小宽度为8（默认前面补空格）
print(f"我的学号是：{studentnum:08}") # 设置最小宽度为8（前面补0）
# 小数：设置精度
shuzi = 1.142857
print(f"shuzi = {shuzi:.3f}")   #遵循四五入规则
print(f"shuzi = {shuzi:.10f}")

#对齐与填充
name = "fangyan"
print(f"my name is {name:20}")  # 默认左对齐，宽度为20，不足后面补空格
print(f"my name is {name:<20}")  # 左对齐<号，宽度为20，不足后面补空格
print(f"my name is {name:>20}")  # 右对齐>号，宽度为20，不足前面补空格
print(f"my name is {name:^20}")  # 居中对齐^号，宽度为20，不足两边补空格
print(f"my name is {name:—^20}")  # 设置填充方式
print(f"my name is {name:_>20}")  # 设置填充方式



# 字符串常见内建函数
# 查找类（find/index/count）
name = "fangyan"
print(name.find("y"))
print(name.find("ya"))
print(name.find("i")) #没找到返回-1

print(name.index("y"))
print(name.index("ya"))
# print(name.index("i")) #index没找到会报错


# 计数count
print(name.count("an"))
print(name.count("y"))
print(name.count("i"))


#修改类（replace / split / strip / lower / upper）
print(name.replace("a","e")) #全替换
print(name.replace("a","e", 1)) #替换一次

st = "fang yan\nni hao"
print(st.split()) #默认看到空格，\n，\t分割
print(st.split(" ")) #只看到空格分割
print(st.split(sep = "a", maxsplit = 2)) #看到空格，分割2次

st = "xxxxxfangannihaoxxx"
print(st.strip()) #默认去首尾空白
print(st.strip("x")) #去首尾

st = "NIhao"
print(st.lower())
print(st.upper())


# 判断类函数（判断字符串属性）
name = "fangyan"
print(name.startswith('fang'))
print(name.endswith('fang'))
print(name.isupper())
print(name.islower())



#编码和解码
# str人类能理解的字符信息
# 计算机存储数据是以字节为单位
# bytes：计算机所能理解的字节信息

# encode（）：编码 ：str -> bytes
# decode（）：解码 ：bytes -> str
st = "我的名字叫方岩"
print(st.encode())

x = b'\xe6\x88\x91\xe7\x9a\x84\xe5\x90\x8d\xe5\xad\x97\xe5\x8f\xab\xe6\x96\xb9\xe5\xb2\xa9'
print(x.decode())



""""
核心总结
1. 字符串基础：用单/双/ 三引号界定，+拼接、*重复、in判断包含关系；
2. 索引切片：左数从 0 开始，右数从 -1 开始；切片［start:stop:step］，包前不包后，步长负则反转；
3. 转义与原始字符串：\n 换行、\t制表符；路径用r""取消转义，避免多写反斜杠；
4. 格式化首选 f-string：f"｛变量｝"直接嵌入，支持运算、数字格式化和对齐，简洁高效； 
5.常用函数：查找用 find /index /count
、修改用 replace /split /strip
、判断用startswith /islower，按需调用；
6.关键提醒：字符串是“不可修改”的，函数操作后会返回新字符串。
"""