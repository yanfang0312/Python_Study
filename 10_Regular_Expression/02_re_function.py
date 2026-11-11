# 回顾：re.match（）（对比参考）
# 功能：从字符串开头开始匹配，开头不符合就返回 None。

import re
res = re.match('th', 'python is good')
print(res.group()) #match只看开头，因为th在中间，所以返回None, group()报错



# 核心函数1: re.search()
# 作用:全局找第一个匹配，
# search（）会遍历整个字符串，不管开头是否匹配，只要找到第一个符合规则的子串就返回结果；
# 如果遍历完都没找到返回 None。
# 就像在一本书里找“苹果”这个词，从第一页读到最后一页，找到第一个“苹果”就停下，不用再找。
# 基本语法：
# re.search（pattern, string, flags=0）

import re
res = re.search('th', 'python is good, i like python')
print(res.group())  #只返回一个th，不符合返回None，和match一样，用group（）也会报错

# 对比：
# 函数 匹配范围 适用场景
# re.match（） 仅从字符串开头匹配   验证字符串是否以特定规则开头（如验证手机号、邮箱格式）
# re.search（）遍历整个字符串，找第一个匹配  从任意位置找符合规则的内容（如从文本中找第一个日期）



# 核心函数2: re.findall()
# 作用: 找所有匹配项(返回列表)
# findall()会遍历整个字符串，找到所有符合规则的非重叠子串，并以列表形式返回；
# 如果没有匹配项，返回空列表([])，不会返回 None。
# 就像在一本书里找“苹果”，把所有出现“苹果”的地方都标记出来，整理成清单。
# 基本语法:
# re.findall(pattern, string, flags=0)

import re
res = re.findall(r'\w{3}', 'python222 i3s good ')
print(res) #['pyt', 'hon', '222', 'i3s', 'goo']
res = re.findall(r'\d', 'python is good ')
print(res) #[]没找到返回空列表



# 核心函数3:re.sub()
# 作用: 替换匹配项
# sub()是 “substitute”（替换）的缩写，会遍历字符串，把所有符合规则的子串替换成指定内容；
# 可以控制替换次数，默认替换所有匹配项。
# 就像在文档里把所有“苹果”替换成“橙子”，可以选择替换前2个，或替换所有。
# 基本语法:
# re.sub(pattern, repl, string, count=0, flags=0)
# pattern ：正则匹配规则；
# rep1：要替换成的新内容（字符串或函数）；
# string：要替换的原始字符串；
# count：可选参数（默认 0，替换所有匹配项；设为1则只替换第一个）；
# flags：可选参数（控制匹配方式）。

import re
res = re.sub(r'\d{3}', 'xxx', 'hallo 这是第123天，气温是13度， 今天的号码是333')
print(res) #没指定默认全替换

print( re.sub('a', '*', '123aAak56aa789A', flags = re.I)) #忽略大小写

# 应用场景
# · 过滤敏感字符（如把文本中的脏话替换成*）；
# · 格式化文本（如把日期中的“_”替换成“p”）；
# · 清理无效字符（如删除文本中的特殊符号、空白字符）。





"""
核心总结
1. 3个核心函数的核心用途：
。re.search（）：全找第一个匹配，返回 Match 对象（失败返回 None）；
。re.findal1（）：全局找所有匹配，返回列表（失败返回空列表）；
。re.sub（）：替换匹配项，返回替换后的新字符串（默认替换所有）。
2．关键区别：
。 match（） vs search（）：前者只匹配开头，后者全局找第一个；
。finda11（）返回列表，不用判断是否为 None（空列表不报错）。
3．实用技巧：
。提取信息用 findall（）（如所有手机号、邮箱）；
。单个匹配用 search（）（如找第一个日期）；
。验证格式用 match（）（如手机号、邮箱格式验证）；
。替换/ 过滤用 sub（）（如打码、清理特殊字符）。
"""