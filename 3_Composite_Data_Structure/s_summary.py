#字符串 string
#拼接
print ("a" + "b")

#重复
print("a"*5 + "b"*3 + "c")

#in / not in
print("a" in "aaa")

#索引、切片
str = "fangyan"
print(str[3])
print(str[-2:-5:-2]) #ag

#转义与原始字符串
print("\tfangyannihao") #制表符（类似缩进）
print("fangyan\nnihao") #换行
print("fang\"yan") #中间要加引号就在前面加\,\不会被输出
print("\\:D\\myfiles\\fangyan") #两个\\来表示一个\
print(r"\:D\myfiles\fangyan") #原始字符串r，(raw)，用前面加r来代替

#格式化字符串, f-string
name = "fangyan"
age = 23
print("我叫", name, "，今年",age,"岁了", sep = "")
print(f"我叫{name}，今年{age}岁了")
print(f"我明年就{age+1}岁了，我的名字写三遍是{name*3}") #还支持表达式
#格式化字符串, f-string, 数字输出
num = 2
num2 = 1.2
print(f"这个整数是{num:5d}")
print(f"这个整数是{num:05d}")
print(f"这个小数是{num2:.2f}")
print(f"这个小数是{num2:.8f}")
#格式化字符串, f-string, 中的字符对齐
string = "fangyan"
print(f"我的名字是{string:>15}")
print(f"我的名字是{string:^15}")
print(f"我的名字是{string:_^15}")

# 查找类（find/index/count）
myname = " fang yan"
print(myname.find("x")) #没找到返回-1
print(myname.index("a")) #没找到会报错
print(myname.count("a"))

#修改类（replace / split / strip / lower / upper）
print(myname.replace("a", "e"))
print(myname.split(sep = "a", maxsplit = 1))
print(myname.strip())
print(myname.lower())
print(myname.upper())
print(myname)

# 判断类函数（判断字符串属性）
print(myname.startswith("f"))
print(myname.endswith("n"))
print(myname.isupper())
print(myname.islower())

#编码和解码
a = "你好吗"
print(a.encode())
x = b'\xe4\xbd\xa0\xe5\xa5\xbd\xe5\x90\x97'
print(x.decode())

"""
----------
"""

#列表 list
li = [1, 2, 3, 4, 5, 6, 7, 8, 9, 2]
# 列表的索引与切片（和字符串用法一致）
print(li[5])
print(li[-2:-7:-2])
# 添加 append extend（只能可迭代对象） #插入 insert
li.append("x")
li.extend("fangyan")
li.insert(0,"m")
print(li)
# 查找
print(li.index("m")) #列表不能和字符串一样用find
# 删除
li.remove(3)
print(li)
# 计数
print(li.count(2))
# 排序
paixu = [2,6,3,7]
paixu.sort() #正序
print(paixu)
paixu.sort(reverse = True) #倒序
print(paixu)
paixu = [2,6,3,7]
paixu.reverse() #反向输出
print(paixu)

"""
----------
"""

#元组 tuple
tup = (1, 2, 3, 4, 5, 6, 7, 8, 9, 2) #单个数字tup = (1, )加逗号，否则是int
# 元组的索引与切片（和列表用法一致）
print(tup[2])
print(tup[-2:-7:-2])
# 核心特性：内容不可修改, 所以仅支持“查看”相关操作，没有添加、删除、修改的函数。
# 查找
print(tup.index(5))
#计数
print(tup.count(2))
#成员判断
print(3 in tup)

"""
----------
"""

#字典dict
info = {"姓名": "fangyan", "性别": "男", "python": 95, "html": 97, "mysql": 100, "爱好":["看书", "听音乐"]}
#key-value对应，key不可以重复否则后面会覆盖前面
# 查找
print(info["姓名"])
print(info.get("姓名", "找不到")) #更推荐get，找不到返回None,也可以自定义
print(info.get("星座", "找不到"))
# 添加 修改
info["星座"] = "摩羯座"
info["姓名"] = "yanfnag"
print(info)
# 删除
#pop #pop（key，default）
print(info.pop("姓名", "找不到")) #先找到被pop删除的，找到了就返回，没有就返回找不到
print(info)
print(info.pop("姓名", "找不到")) #如果没有找到需要被删除的元素，且没有指定返回值，则会报错
print(info)
#clear #全删
info.clear()
print(info)
# 其他
# 获取所有键、值、键值对
# keys（）获取字典中所有的键
# values（）获取字典中所有的值
# items（）获取字典中所有键值对

"""
----------
"""

#集合set
s = {'a','a','b','a','c'} #集合会自动去重 # 如果s={},它是dict，要s=set（）才是一个集合
print(s)
# 集合是无序的，且只能存不可变的数字，str，tuple，不能存list，dict可变元素
# 添加
s.add('x') #单个元素>>>类似列表里的append
print(s)
s.update('yanfang') #update（可迭代对象）>>>类似列表里的extend
print(s)
# 删除
s = {1, 2, 3, 4}
s.remove(1) #不存在报错
s.discard(1) #不存在不报错推荐
s.clear()
print(s)
# 运算
# 交集 & intersection（） 找两个集合的共同元素
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
print("交集", s1 & s2)
print("交集", s1.intersection(s2))
# 并集 | union（） 合并两个集合（自动去重）
print("并集", s1 | s2)
print("并集", s1.union(s2))










