#定义列表
li = ["a", "b", "c", "d", 1, 2, 3] # 数据需要使用多次，定义变量保存，能够提高数据的复用性和可维护性
print(li, type(li))

# 列表的索引与切片（和字符串用法一致）
print(li[1])
print(li[1:3:1]) #包前不包后
print(li[::-2])

#与字符串不同，列表中数据可以被修改
li = ["a","b","c"]
li[1] = "FY"
print(li)

grades = [[90, 96], [87, 68], [98, 89]]
print(grades[0]) # grades的第一个元素（子列表）
print(grades[0][0]) # 子列表中的第一个元素
print(grades[2][1])



#列表常见内建函数
grades = [90, 96, 87, 68, 98, 89]
grades.append(100)

# grades.extend(100) # TypeError：'int'object is not iterable extend（）只能放 可 迭 代 对 象 (字符串、列表、元组、字典、集合）
grades.extend("abcd") # 将可迭代对象拆分成- 个个元素，并逐一添加到列表中
grades.extend ([11, 22, 33])

grades.insert(1, 100) #在下标为1的地方增加100这个元素
print(grades)

# 查找元素   #list不能用find函数
li = [1, 2, 1, 3, 5, 7, 2]
print(li.index(2)) #返回2的下标
print(li.index(7)) #返回7的下标

# 计数
print(li.count(2))
print(li.count(8))

# 删除
li.remove(2) #删除找到的第一个2
li.remove(8) #删除不存在的会报错
print(li)

# 排序与反转
# sort（）默认升序（从小到大）排序
# sort （reverse=True）降序（从大到小）排序
# reverse（）反转列表顺序（倒过来）

li = [3, 1, 4, 1, 5, 7, 9, 2]
li.sort()
li.sort(reverse = True)
li.reverse()
print(li)
# 字符元素组成的列表也可以排序
li = ["b", "f", "d", "c", "a", "e"]
li.sort() #根据字符串的ascii编码排序
print(li)

"""
核心总结
1. 列表本质：有序的“万能储物筐“，用[]定义，元素间用逗号分隔，支持任意数据类型。
2． 核心操作：
。访问：索引（取单个）、切片（取部分），规则和字符串一致；
。修改：直接通过 列表［索引］= 新值 修改元素；
。嵌套：列表里装列表，通过“外层索引＋内层索引”访问嵌套元素。
3．常用函数：
。添加：append（）（加1个）、extend（）（加多个）、insert（）（指定位置加）；
。查找：index（）（找索引）、count（）（统计次数）；
。删除：remove（）（删第一个匹配值）；
。排序：sort（）（升/降序）、 reverse（）（反转）。
4.关键提醒：列表是“可修改”的，操作后直接改变原列表；
。函数操作时注意不存在的元素会报错（如 index（）、remove（））。
"""



