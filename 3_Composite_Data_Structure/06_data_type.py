# 列表（list）可修改的有序数据筐 有序、可增删改、元素可重复
# 元组（tuple）不可修改的有序数据筐 有序、不可修改、元素可重复
# 字典（dict）键值对映射表 有序、键唯一、可增删改
# 集合（set）自动去重的无序数据筐 无序、元素唯一、支持集合运算

#in / not in
#字符串
print('a' in 'abc')
#列表
print(1 in [1,2,3])
#元组
print(1 in (1,2,3))
#字典
print('name' in {'name': 'fangyan', 'age': 23}) #默认判断键名key
print(18 in {'name': 'fangyan', 'age': 23}.values()) #加values来判断内容在不在
#集合
print(1 in {1,2,3})

#len
print(len('abc'))
print(len([1,2,3]))
print(len({'name': 'fangyan', 'age': 23}))
print(len({1,2,3,4}))

#del
#删除变量
data = 10
del data
print(data) #NameError: name 'data' is not defined
#删除列表中的元素
li = [1,2,3]
del li[2]
print(li)
#删除字典中key-value对
dic = {'a': 1, 'b': 2}
del dic['a']
print(dic)

# max()
# sum()
# min()


#类型转换
print(int(1.9), type(int(1.9)))
a = '123'
print(a, type(a))
a = float(a) #将字符串转换为float，int等等
print(a, type(a))

#bool()
#非0非空就即是True
print(bool(0)) #0>>>False
print(bool(0.0)) #0>>>False
print(bool('')) #空>>>False
print(bool(' ')) #注意空格True
print(bool('1'))
print(bool(''))

#str() 把任何数据转换成字符串
data = [1,2,3]
data = str(data)
print(data, type(data))

#eval(str):str -> int,float,list,dict,tuple,set 把字符串转换成任意合适的数据类型,类似于去除字符串中的引号
st = eval(input('请输入：'))
print(st, type(st))

#list(), tuple(), set()
print(list('fangyan'))
print(tuple('fangyan'))
print(set('fangyan'))
#dict()
# print(dict(['a', 1, 'b', 2, 'c', 3])) #会报错
print(dict([('a', 1),('b', 2),('c', 3)]))

"""
核心总结
1. 类型选择：
。单个数据：数字用 int /float，文字用str，判断用boo1，无数据用None； 
。多个数据：需要修改用 1ist，固定不变用 tuple，键值关联用 dict，去重/对比用 set。 
2. 通用技巧：in判断存在、len（）算长度、del删除、 sum（）/max（）/ min（）处理数值，这些操作通用且高频。
3.类型转换：用对应函数即可，重点记住 str（）（万能转文字）、int（）/ float（）（文字转数字）、 set（）（去重）。
4.关键区别：
。可修改 vs 不可修改：list / dict / set 可修改，str / tuple 不可修改；
。有序 vs 无序： str / 1ist / tuple / dict 有序，set 无序；
。唯一 vs 重复：dict 键唯一、set 元素唯一，其他类型（除None）支持重复。
"""

