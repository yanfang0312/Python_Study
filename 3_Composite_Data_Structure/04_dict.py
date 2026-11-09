# 定义字典（存储用户信息）
list = ["fangyan", "男", 95, 97, 100]
#映射（对应）
info = {"姓名": "fangyan", "性别": "男", "python": 95, "html": 97, "mysql": 100, "爱好":["看书", "听音乐"]}
print(info, type(info)) # <class 'dict'>

# 注意：
#   键（key）必须唯一，不能重复（比如不能有两个 “name” 键）；
dic = {"name": "fangyan", "name": "yanfang"}
print(dic) #重复会覆盖，即yanfang覆盖前面的fangyan
#   值（value）可以重复，也可以是任意类型（包括列表、字典）。


# 查找
# 方法一：dic[key], 直接通过键取值
info = {"姓名": "fangyan", "性别": "男", "python": 95, "html": 97, "mysql": 100, "爱好":["看书", "听音乐"]}
print(info["python"])
# print(info["语文"]) #找不到会报错

# 方法二：get(key, default)，安全取值，推荐
print(info.get("python"))
print(info.get("语文")) #找不到返回默认值"None"
print(info.get("语文", "找不到不到")) #也可自定义返回内容


#字典的的修改和添加
info = {"name": "fangyan", "age": 13}
info["age"] = 23 #元素存在，就修改
info["tel"] = 1891298 #元素不存在，就添加新元素
print(info)

#元素的删除
# 方式 1：pop（key，default）（删除指定键值对）
# 语法：字典名.pop（键，默认值），删除指定键对应的键值对，返回被删除的 value；键不存在则返回默认值（无默识值则报错）。
info = {"name": "fangyan", "age": 23}
print(info.pop("age")) #先找到并返回该键，然后再删除
print(info)
print(info.pop("tel")) #键不存在且无返回值则报错
print(info.pop("tel","我找不到")) #设置了返回值后，没找到键就会返回设置的返回值

# 方式 2：clear（）（清空所有元素）
# 语法：字典名.clear（J，删除字典中所有键值对，变成空字典。
info = {"name": "fangyan", "age": 23}
info.clear()
print(info)

# 其他实用操作：
# 获取所有键、值、键值对
# keys（）获取字典中所有的键
# values（）获取字典中所有的值
# items（）获取字典中所有键值对
info = {"姓名": "fangyan", "性别": "男", "python": 95, "html": 97, "mysql": 100, "爱好":["看书", "听音乐"]}
print(info.keys())
print(info.values())
print(info.items()) # 获取所有键值对（每一个键值对以元组形式返回，元组中的第一个元素是键名，第二个元素是值）



"""
核心总结
1.字典本质：有序的“键值对容器”，用｛key:value｝ 定义，键唯一且不问变，值可任意。
2.核心操作：
。查找：优先用 get（key，default），安全不报错；dict［key］找不到会报错； 
。增改：字典名［键］= 值，键存在则改、不存在则会被添加加；
。删除：pop（key）删指定键值对，clear（）清空字典；
。遍历：keys（）取所有键、values（）取所有值、items（）取所有键值对。
3.关键优势：通过键快速查找值，不用遍历，比列表查询效率高，适合存储关联数据。
4.实用技巧：存储用户信息、配置参数、映射关系时，优先用字典，逻辑更清晰。
"""