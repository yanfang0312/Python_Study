# 引言：文件操作是 Python 的核心实用技能——能让程序读取本地文件（比如 txt 文档、Excel数据）、
# 写入数据到文件（比如保存程序结果、日志），实现数据的“持久化存储”（关机后数据不丢失）。
# 学会文件操作，就能让程序不再“健忘〞，轻松实现数据的留存与复用。

# 文件操作的3个固定步骤
# 无论读还是写文件，都遵循“打开一操作一 关闭”的流程：
# 1.打开文件：用 open创建文件对象，建立程序与文件的连接。
# 2.读写操作：读（将文件内容加载到内存）或写（将内存数据存入文件）。
# 3.关闭文件：用close（）释放系统资源，避免占用内存或文件冲突。



# 2.打开与关闭文件
# 2.1打开文件：open()
# 文件对象 = open（文件路径，访问模式，encoding = "编码格式"）
# 3 个关键参数：
#  ·文件路径：文件在电脑上的位置（如 C：\test.txt）；
#  ·访问模式：控制文件读写权限（如n只读、w只写，后面详细讲）；
#  ·encoding ：文本文件的编码格式（推荐 utf-8，避免中文乱码，二进制文件不用加）。
# 2.2关闭文件：close()
# 文本文件：指定utf-8编码，只读模式
f = open("test.txt", "r", encoding="utf-8")
# (中间省略读写操作)
f.close() # 关闭文件


# 2.3.更安全的方式：with 语句（推荐）
# 用 with 语句打开文件，代码块执行完后会自动关闭文件，不用手动写close（），避免遗漏。

with open("test.txt", "r", encoding="utf-8") as f:
    # (读写操作)
    print(f.encoding) # 输出test.txt的编码格式

print(f.closed)  # 检测文件的关闭状态->True代表已关闭



# 3.文件读写（重点）
# 3.1.文件访问模式
# 模式 功能描述 是否创建新文件 注意事项
# r 只读（默认）否（文件不存在报错） 只能读，不能写
# w 只写 是（文件不存在创建，存在则覆盖内容）只能写，不能读
# a 追加 是（文件不存在创建，存在则写在末尾）只能写，不能读
# r+ 读写 否（文件不存在报错）可同时读写，不覆盖原有内容
# w+ 读写 是（文件不存在创建，存在则覆盖）可同时读写
# a+ 读写 是（文件不存在创建，存在则追加）可同时读写，写在末尾
# 关键：二进制文件操作需加 b 模式（如rb、wb、 ab+等）。



# 3.2.读取文件：3种常用方法
# 适用于文本文件，二进制文件读取用 read（）即可。
# 3.2.1. read（n）：读取指定字符 /字节
# 语法：文件对象.read（n），n为读取的字符数（文本模式）或字节数（二进制模式）。
# 省略n：读取整个文件内容。
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read(3)
print('读取到的内容是:', content)

with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(f'读取到的内容是\n{content}')

# 3.2.2．readline()：逐行读取
# 每次读取1行，文件指针自动移到下一行，适合大文件（避免占用过多内存）。
# 示例：
with open("test.txt", "r", encoding="utf-8") as f:
    line1 = f.readline()
    line2 = f.readline()
    line3 = f.readline()
print('第一行:', line1, end='')
print('第二行:', line2)
print('第三行:', line3) #没有第三行返回空字符
# 输出中间有空格是因为把文本中的换行符也读进去了

# 3.2.3. readlines()：读取所有行（返回列表）
# 把文件所有行作为列表元素返回，每行是一个字符串，适合小文件。
# 示例：
with open("test.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
print('所有行：', lines) # ['测试文件\n', 'abc\n']

for line in lines: # 遍历列表，打印每行
    print(line)
# 测试文件
#
# abc



# 3.3. 写入文件：write()
# 基本语法：
# 文件对象.write（内容）
#  · 文本文件：内容必须是字符串
#  · 二进制文件：内容必须是字节串（bytes 类型）
# 示例1：文本文件写入（覆盖/追加）
# 只写模式（w）：文件不存在则创建，存在则覆盖原有内容
with open('test.txt', 'w') as f:
    print(f.encoding) #输出编码格式
    f.write('\nfangyan2')
# 追加模式（a）：文件不存在则创建，存在则新内容会加在文件末尾，不会覆盖旧内容
with open('test2.txt', 'a') as f: #只能写，不能读
    print(f.encoding) #输出编码格式
    f.write('nihao')
    f.read() #会报错这里，因为是'a',只写不能读

# 示例2：二进制文件写入（如备份图片）
# 先读取文件
with open('image.JPG','rb') as f:
    image_data = f.read()

# 写入新图片
with open('image2.JPG','wb') as f2:
    f2.write(image_data)
print('图片创建成功！')

with open("test.txt", 'a+', encoding="utf-8") as f:  # a+ 可读可写
    f.write("\nhello world, hello yan！2")
    print('读取内容：', f.read()) #为什么输出是空字符？

# 3.4.进阶：文件指针定位（了解）
# 文件指针：就像一个标记，指示下次读写的起始位置
# 读模式（r、r+）指针在文件开头
# 写/追加模式（w、w+、a、a+）指针在文件末尾
# 常用方法：
# 1．tell(): 返回当前指针位置（字节数）；
# 2. seek （offset,whence）:移动指针
#     （offset：偏移量；whence：参考点：0【文件开头】 1【当前位置】，2【文件末尾】）。
# 示例：读取后移动指针到开头
with open("test.txt", 'w+', encoding="utf-8") as f:  # a+ 可读可写
    f.write("hello world, hello yan") #写入内容
    print('当前指针位置：', f.tell()) #指针位置22
    f.seek(0,0) #移动指针到文件开头
    print('当前指针位置2：', f.tell())  #指针位置0
    content = f.read()
print('读取内容：', content)

# 4.避坑指南：中文乱码与常见错误
# 4.1. 中文乱码：必加 encoding='utf-8'
# Windows 系统默认编码是 GBKL，Python 读取中文文件时，必须指定 encoding="utf-8"，否则会乱码或报错。

# with open('test.txt', 'w', encoding='utf-8') as f：
#       print(f.encoding) # utf-8
#       f.write('hallo，yan')

# with open('test.txt', encoding='utf-8') as f：
#       print(f.encoding) # utf-8
#       print(f.read())

# 4.2.常见错误及解决
# 1. FileNotFoundError：文件不存在（检查路径是否正确，或用w/a 模式创建）。
# 2. io.Unsupportedoperation ：读写权限不匹配（比如r 模式下尝试写，改模式为，r+）。
# 3. UnicodeDecodeError：编码不匹配（指定正确的 encoding，如 utf-8）。




"""
核心总结
1. 文件操作流程：
打开（ open（）/ with ）一> 读写（read（）/ write（））一> 关闭（自动/close（））。
2. 关键参数：
。访问模式：r 只读、w 只写（覆盖）、a 追加、rb / wb 二进制读写；
。encoding：文本文件用 utf-8，二进制文件不用加。
3.读取方法：
。read（n）：读指定字符/字节，适合小文件；
。readline（）：逐行读，适合大文件；
。readlines（）：读所有行（列表），适合小文件。
4.写入方法：write（）（文本写字符串，二进制写字节串）。
5.推荐用法：用 with 语句自动关闭文件，避免资源泄露。
"""