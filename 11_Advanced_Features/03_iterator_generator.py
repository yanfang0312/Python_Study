# 迭代器&生成器
# 引言：迭代器和生成器是 Python 的“内存优死神器”——能轻松解決“大数据占满内存”的难题，
# 比如处理 100万条数据时，无需像列表那样一次性加载全部，而是按需生成、即用即释。
# 虽然涉及惰性计算的核心逻辑，但本质是“高效利用内存”的设计思路。
# 掌握这两个特性，能摆脱内存限制的束缚，轻松应对超大文件、流式数据等场景，是处理大数据的必备技能。

# 1. 可迭代对象（能被 for 循环遍历的对象）
# 1.1.什么是可迭代对象？
# 可迭代对象就像“装满东西的容器”，比如装满苹果的篮子、写满文字的笔记本，你可以一个个拿出里面的东西（遍历）。
# 1.2. 常见的可迭代对象
# •内置数据类型：字符串（str）、列表（list）、元组（tuple）、字典（dict）、集合（set）、range 序列；
# •其他：文件对象、迭代器、生成器。
# 1.3. 如何判断一个对象是否可迭代？
# 用 isinstance（）结合 collections.abc.Iterable 类，就能快速判断。
# 第一步，导入判断工具
from collections.abc import Iterable
# 第二步，通过isinstance(对象，类型)判断
print(isinstance([1,2,3], Iterable))   #True
print(isinstance({'name': 'fy', 'age': 18 }, Iterable))   #True
print(isinstance('hallo', Iterable))   #True
print(isinstance(range(10), Iterable))   #True
print(isinstance(123, Iterable))   #False

# 1.4. 可迭代对象的核心条件
# 一个对象要能被 for 循环遍历，必须满足：
# 1.实现了__iter__方法（这是 Python的“魔法方法”，不用手动写，内置可迭代对象都自带）；
# 2.__iter__方法会返回一个“迭代器”（后面重点讲）。



# 2. 迭代器：记录遍历位置的“指针”
# 2.1. 什么是迭代器？
# 迭代器是可迭代对象的“底层驱动”——它就像一个“指针”，记住当前遍历到哪个元素，
# 每次调用它，就返回下一个元素，直到所有元素遍历完。
# 生活案例：你用遥控器换台，遥控器就是“迭代器”，按一次“下一个”（next（）），
# 就切换到下一个频道（元素），直到所有频道都看完（抛出异常，停止遍历）。
# 2.2. 选代器的2个核心方法

li = [1,2,3]

# for i in li:
#     print(i)

# 通过iter(可迭代对象)获取对应的迭代器
# print(iter(li)) # <list_iterator object at 0x100b65450>
li_iter = iter(li)

# 通过 next（迭代器）逐个获取元素
print(next(li_iter))
print(next(li_iter))
print(next(li_iter))

# 遍历完所有元素，再调用 next()或抛出异常
print(next(li_iter)) # StopIteration报错

# 2.3. for 循环的工作原理
# 我们平时用 for 循环遍历可迭代对像，底层其实是自动做了3件事：
# 1. 调用 iter（可迭代对象），获取迭代器；
# 2. 不断调用 next（迭代器），获取下一个元素，赋值给循环变量（如i）；
# 3. 当遍历完所有元素，next（）会抛出 stopIteration 异常，fon 循环自动捕获这个异常，结束循环。
# 简单说：for循环是迭代器的“语法糖”，帮我们省去了手动调用 next（）和处理异常的麻烦！

# 2.4.      可迭代对象 vs 迭代器（核心区别）
# 对比维度   可迭代对象（如列表、字符串）    迭代器（如 iter（列表）返回的对象）
# 遍历方式   只能用 for 循环遍历           可用 next（）逐个获取，也可用 for 循环
# 核心方法   __iter__方法（返回送代器）     有__iter__方法（返回自身）和__next__方法
# 内存占用   一次性加载所有数据到内存        按需生成数据，不占额外内存
# 可重复使用 可以重复遍历（每次for循环都重新获取迭代器） 一次性的，遍历完后不能再用（需重新创建）

# 关键提醒
# 如果内置迭代器满足不了需求，也可以自己写迭代器类，核心是实现 __iter__ 和 __next__ 方法。
# 自定义一个迭代器，生成1-5的数字
class MyIterator:
    def __init__(self):
        self.current = 1

    # 实现__iter__方法，返回自身
    def __iter__(self):
        return self

    # 实现__next__方法，返回下一个元素
    def __next__(self):
        if self.current > 5:
            # 抛出 StopIteration 异常，表示迭代结束
            raise StopIteration
        # 返回当前数字，然后+1
        result = self.current
        self.current += 1
        return result

# 使用自定义迭代器
my_iter = MyIterator()
for i in my_iter:
    print (i)

print(next(my_iter))
print(next(my_iter))
# 迭代器是一次性的，再次遍历无结果
for i in my_iter:
    print (i)
    # 不像next()会报错，for循环可以自动捕获异常


# 3.生成器：特殊的迭代器（内存优化神器）
# 3.1. 什么是生成器？
# 生成器是“自带迭代器功能的特殊函数/表达式”，本质是迭代器，但比手动写迭代器简单10倍！
# 它的核心是“惰性计算”——不用提前生成所有数据，用到的时候才生成，用完就释放，极大节省内存。
# 生活案例：面包店不一次性烤1000个面包（占仓库），而是顾婆来一个烤一个（按需生成），这就是生成器的思路。

# 3.2.为什么需要生成器？
# •列表的痛点：处理 100万条数据时，［i for i in range（1000000）］
# 会一次性加载所有数据到内存，导致内存爆满；
# •生成器的优势：（i for i in range（10000000））不会加载任何数据到内存，
# 只有调用时才生成下一个元素，内存占用几乎可以忽略。


# 3.3. 生成器的 2种定义方式（重点！）
# 方式 1：生成器表达式（最简单）
# 把列表推导式的［］改成（），就是生成器表达式，语法简单。示例：

# 列表推导式：［表达式 for 变量 in 可迭代对象 if 条件］ >>> 一次性生成数据，占内存
li = []
# 生成一个列表，保存数字1-19
for i in range(1, 11):
    li.append(i)
print(li)

print([i for i in range(1, 11)])

# 生成一个列表，保存 列表［1，2，3，4，5，6，7，8, 9，10］ 中每个元素乘以5的结果
li = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
li2 = []
for i in li:
    li2.append (i * 5)
print(li2)

print([i * 5 for i in li])

# 生成一个列表，保存 1-10 中的所有偶数（能被2整除 ==》除以2没有余数）
li = []
for i in range(1, 11):
    if i % 2 == 0:
        li.append(i)
print(li)

print([i for i in range (1, 11) if i % 2 == 0])

li = [i for i in range(1, 1001)]
print(li, type(li))


# >>> 生成器表达式：不生成数据，只返回生成器对象，省内存
gen = (i for i in range(1, 1001))
print(gen, type(gen))
# <generator object <genexpr> at 0x10258dfc0> <class 'generator'>
# 不是直接输出所有数据

# 通过 next（）调用生成器，按需获取数据
# print (next (gen))
# print (next (gen))
# print (next (gen))

# 使用for循环遍历生成器，更简洁
for num in gen:
    if num > 100:
        break
    print (num)

# 处理大数据时，优先使用生成器表达式


# 方式 2：生成器函数（带 yield 关键字）
# 在函数体内加入yield 关键字，这个函数就变成了生成器函数 —— 调用时不会执行函数体，
# 而是返回一个生成器对象，只有用 next（）或 for 循环触发，才会执行函数体，
# 遇到 yield 就返回值并暂停。
# yield 的核心作用：返回值+暂停函数＋保存状态
# （和 return的区别： return 会终止函数， yield 只是暂停）。


# 需求：写一个生成器函数，逐步返回水果名称
# 定义生成器函数（带有 yield 关键字的函数）
def fruit_generator():
    print('开始生成水果...')
    yield'苹果'   #返回苹果 + 暂停函数 + 保存苹果的状态
    print('继续生成水果...')
    yield'香蕉'
    print('最后生成水果...')
    yield'橙子'

# 调用生成器函数（不执行函数体），生成生成器对象
gen = fruit_generator()
print(gen, type(gen))
# <generator object fruit_generator at 0x102d5aec0> <class 'generator'>

# 如何取值？
# 通过next()
# 第一次调用 next（），执行到第一个 yield
print(next(gen))
# 第二次调用 next（），从暂停处继续，执行到第二个 yield
print(next(gen))
print(next(gen))
# 第四次调用 next（），没有下一个yield，抛出异常 StopIteration
print(next(gen))

# 使用for循环遍历生成器（触发函数体执行，自动处理异常）
for i in gen:
    print(i)

# 注意：生成器也是一次性的，再次遍历无结果
for i in gen:
    print(i)

# yield 能分步生成数据，适合处理需要分阶段完成的任务

# 3.4. 生成器的核心优势
# 1. 节省内存：按需生成数据，不一次性加载，适合处理大数据。
# 2. 简化代码：不用手动实现 __iter__ 和 __next__ 方法，比自定义迭代器简单。
# 3. 支持暂停恢复： yield 能保存函数状态，下次调用从暂停处继续，适合分步处理任务。

# 核心概念对比：可迭代对象 vs 迭代器 vs 生成器
# 概念      核心定义               关键特征               内存占用                   适用场景
# 可迭代对象 能被 for 循环遍历的对象  有_iter_方法返回迭代器  一次性加载所有数据（如列表）  数据量小，需要重复遍历
# 迭代器    记录遍历位置的对象       有_iter_和_next_方法   按需生成，不占额外内存       自定义遍历逻辑，一次性遍历
# 生成器    特殊的迭代器（惰性计算）  用（）或 yield 定义，自带迭代器功能  几乎不占内存     大数据处理，分步生成数据

# 记忆口诀:
# 可迭代对象：能for循环，如列表、字符串；
# 迭代器：能 next()，一次性，如 iter（列表）；
# 生成器：特殊迭代器，省内存，如（）表达式、带 yield 的函数。

# 包含关系：
# 可迭代对象 >迭代器对象 >生成器对象

# •生成器一定是迭代器，迭代器一定是可迭代对象；
# •可迭代对象不一定是迭代器（如列表），迭代器不一定是生成器（如自定义迭代器类）。

# >>>>> 生成器它是简化版的迭代器, 迭代器是可迭代对象的底层驱动

# 避坑指南（新手必看！）
# •选代器是“一次性”的：遍历完后，再调用 next（）会抛出异常，需重新创建迭代器；
# •生成器函数调用不执行：gen = fruit_generator（）不会执行函数体，只有 next（gen）或for循环才会触发；
# •生成器不能重复遍历：和迭代器一样，遍历完后不能再用，需重新调用生成器函数/表达式；
# • yield 和 return 不能共存：生成器函数中，return 会终止迭代，后续的yield 不会执行。





"""
核心总结
1.可迭代对象：能被 for 循环遍历，核心是有 __iter__ 方法；
2.迭代器：能通过 next（）逐个取值，核心是有__next__方法，一次性遍历，省内存；
3.生成器：特殊迭代器，核心是“惰性计算”，定义方式有2种：
。生成器表达式：（表达式 for 变量 in 可迭代对象）；
。生成器函数：带yield 关键字的函数，调朋返回生成器对象；
4. 核心价值：处理大数据时，用生成器替代列表，避免内存爆满；
5．实战技巧：
。数据量小（<10000）：用列表（方便重复遍历）；
。数据量大（>10000）：用生成器（省内存）；
。自定义遍历逻辑：用迭代器；
。分步生成数据：用生成器函数（yield 暂停恢复）。
"""