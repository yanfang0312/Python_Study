# 定义元组
tup = (1,2,3)
print(tup, type(tup))

#注意：如果元组中只有一个元素，未尾必须加逗号，否则将不是元组
tup = (1)
print(tup, type(tup)) #1 <class 'int'>

tup = (1,)
print(tup, type(tup))


#元组的索引与切片（和列表、字符串用法一致）
tup = (1,2,3,4)
print(tup[1])
print(tup[-2])

tup = (1,2,3,4,5,6,7,8,9,10)
print(tup[2:6:2])
print(tup)
print(tup[-1:-5:-2])

#元组核心特性：内容不可修改
tup = (1,2,3)
tup[1] = 10 #TypeError: 'tuple' object does not support item assignment
print(tup)

# 元组仅支持“查看”相关操作，没有添加、删除、修改的函数。
# 成员判断（in/ not in）
weekdays = ("星期一", "星期二", "星期三", "星期四", "星期五", "星期五", "星期六", "星期天")
print("星期一" in weekdays)
print("星期" in weekdays)
print("星期八" not in weekdays)

# 查找
nums = (1, 2, 3, 1)
print(nums.index(1))
print(nums.index(3))
# print(nums.index(8)) #ValueError: tuple.index(x): x not in tuple

#计数
print(weekdays.count("星期五"))
print(weekdays.count("星期八")) #返回0，表示不存在

"""
元组（tuple）
定义符号：圆括号（）（单元素要在结尾加逗号）
是否可修改：不可修改（仅查询）
常用场景：存储固定不变的数据（如坐标、常量）
常用操作：in/not in、index（）、count（）

列表（list）
定义符号：方括号[]
是否可修改：可修改（添加、删除、修改元素） 
常用场景：存储需要动态调整的数据（如用户列表） 
常用操作：append（）、 remove（）、sort（）等
"""

"""
核心总结
1.元组本质：有序、不可修改的“固定数据筐”，用（）定义，单元素必须加逗号。
2. 核心操作：
。访问：索引（取单个元素）、切片（取部分元素），规则和列表、字符串一致； 
。查询：in/not in 判断存在、index（）找索引、count（）统计次数。
3. 关键区别：和列表比，元组不可修改，适合存储不需要改动的数据，操作更简单。
4. 实用技巧：如果数据创建后不会变（比如周一到周日、经纬度），优先用元组，更安全高效。
"""