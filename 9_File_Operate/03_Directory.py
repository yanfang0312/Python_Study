# 目录常用操作
# 引言：之前学了文件的读写，现在来掌握文件和目录的“管理操作”——
# 比如重命名文件、删除文件、 创建文件夹、查看目录内容等。
# 这些操作不用手动打开文件夹逐个点击，Python 的 os 模块就能帮我们一键搞定。
# 借助它提供的方法，程序可以自动完成这些管理工作，既能避免手动操作的繁琐，还能減少误操作，
# 新手也能轻松实现文件目录的自动化管理。

# 1.核心前提：导入os模块
# 所有目录/文件管理操作都需要先导入 os 模块（Python 內置模块，不用安装），一行代码搞定：
import os #导入os模块

# 2.文件操作：重命名与删除
# 2.1.重命名文件/目录：os.rename()
# 核心功能：给文件或目录改名字，还能实现“移动文件到同一磁盘的其他目录”（本质是改路径-+改名字）。
# 基本语法：os.rename（源路径，目标路径）
#  · 源路径：文件/目录的原始路径（相对路径或绝对路径）；
#  · 目标路径：修改后的新路径（如果只改名字，路径不变；如果移动，改路径即可）。

# 示例：
os.rename('test.txt', 'test.txt')
os.rename('test.txt', '/9_File_Operate/test.txt')
os.rename('/Users/fangyan/PycharmProjects/PythonStudy/9_File_Operate/test.txt', '/9_File_Operate/test.txt')

# 避坑注意：
#  · 源路径必须存在，否则报错 FileNotFoundError（文件 /目录不存在）；
#  · 不支持跨磁盘移动（比如从D盘移到E盘），会报错 winError；
#  · 目标路径如果已存在同名文件/目录，会直接报错（谨慎操作！）。



# 2.2. 删除文件：os.remove()
# 核心功能：删除指定路径的文件（只能删文件，不能删目录）。
# 基本语法：os.remove（文件路径）

# 示例1：删除当前日录的“image2.JPG"文件
os.remove('image2.JPG')
# 示例2：删除指定目录的文件（绝对路径）
os.remove('/Users/fangyan/PycharmProjects/PythonStudy/9_File_Operate/image2.JPG')

# 避坑注意：
#  · 文件必须存在，否则报错 FileNotFoundError；
#  · 只能删除文件，不能删除目录（删目录用 os.rmdir()，后面讲）；
#  · 删除后无法恢复（除非有备份），谨慎操作！



# 3. 目录操作：创建、删除与查看
# 3.1. 创建目录（文件夹）：os.mkdir()
# 核心功能： 创建一个新的空目录（文件夹）。
# 基本语法：os.mkdir（目录路径）

# 示例1：在当前目录创建文件夹
os.mkdir('fy')
# 示例2：在指定磁盘创建目录（绝对路径）
os.mkdir('/Users/fangyan/PycharmProjects/PythonStudy/9_File_Operate/fy')

# 避坑注意：
#  · 目录不能已存在，否则报错 FileExistsError（文件已存在）；
#  · 父目录必须存在（比如要创建 E：\a\b，必须先有 E：\a 目录，否则报错）。



# 3.2. 删除目录（文件夹）： os.rmdir()
# 核心功能: 删除指定的空目录（只能删空目录，目录里有文件/子目录会报错）。

# 示例1：删除当前目录的空目录
os.rmdir('fy')
# 示例2：删除指定磁盘的空目录（绝对路径）
os.rmdir('/Users/fangyan/PycharmProjects/PythonStudy/9_File_Operate/fy')

# 避坑注意：
#  · 目录必须存在，否则报错 FileNotFoundError；
#  · 目录必须为空（没有文件、没有子目录），否则报错 winError 145（目录不是空的）；
#  · 删除后无法恢复，谨慎操作！



# 3.3.查看当前工作目录： os.getcwd()
# 3.3.1. 核心功能:获取 Python 脚本当前运行的目录（返回绝对路径），相当于“知道自己现在在哪个文件夹里”。
# 示例：
current_dir = os.getcwd() #获取当前工作目录
print('当前工作目录：', current_dir)
# 输出示例：/Users/fangyan/PycharmProjects/PythonStudy/9_File_Operate



# 3.4.查看目录内容：os.listdir()
# 3.4.1. 核心功能：获取指定目录下的所有文件和子目录，返回一个列表（元素是文件名/ 目录名）。
# 3.4.2．基本语法
# os.listdir（目录路径）# 目录路径省略则默认当前工作目录
# 示例1：查看当前日录的所有内容
current_files = os.listdir()
print('当前目录内容：', current_files)
# 输出示例：［'test.txt'，'test.txt'］

# 示例2：查看指定目录的内容（绝对路径）
user_files = os.listdir('/Users/fangyan/PycharmProjects/PythonStudy/8_Object-Oriented')
print('user_files内容：', user_files)



# 4.路径检验：判断文件/目录是否存在
# 4.1.检验路径是否存在： os.path.exists()
# 核心功能：判断指定路径（文件或目录）是否存在，返回 True（存在）或 False（不存在）。
import os
print(os.path.exists('test.txt'))
print(os.path.exists('fy'))
print(os.path.exists('/Users/fangyan'))

# 4.2. 检验是否为文件： os.path.isfile()
# 核心功能：判断路径是否存在，且是一个文件（返回 True / False）。
import os
print(os.path.isfile('01_file_ operate.py')) # 路径存在且为文件 True
print(os.path.isfile('test.txt')) # 路径不存在 False
print(os.path.isfile('9_File_Operate')) #路径存在但不是文件 False

# 4.3.检验是否为目录： os.path.isdir()
# 核心功能：判断路径是否存在，且是一个目录（返回 True / False）。
import os
print(os.path.isdir('/Users/fangyan/PycharmProjects/PythonStudy/8_Object-Oriented')) # 路径存在且为目录 True
print(os.path.isdir('01_file_ operate.py')) # 路径存在但为文件 False
print(os.path.isdir('haha')) # 路径不存在


# 5. 实战组合：安全操作示例 结合路径检验，避免报错（比如删除前先判断是否存在）：
import os

#示例：安全删除文件
file_path = 'test.txt'
if os.path.isfile(file_path):     # 先判断是文件且存在
    os.remove(file_path)
    print(f'文件｛file_path｝删除成功！')
else:
    print(f'文件｛file_path｝不存在，无需删除～')

# 示例：安全创建目录
dir_path = 'new_dir'
if not os.path.exists(dir_path):     # 先判断目录存不存在
    os.mkdir(dir_path)
    print(f'目录｛dir_path｝创建成功！')
else:
    print(f'目录｛dir_path｝已存在，无需创建～')

'''
核心总结：
1. 所有操作需先导入os 模块（import os）
2. 文件操作：
。重命名 / 移动：os.rename（源路径，目标路径）（同磁盘可用）；
。删除文件：os.remove（文件路径）（只能删文件，谨慎！）。
3. 目录操作：
。创建目录：os.mkdir（目录路径）（不能已存在）；
。删除目录：os.rmdir（目录路径）（只能删空目录，谨慎！）；
。查看当前目录：os.getcwd()（返回绝对路径）；
。查看目录内容：os.listdir（目录路径）（返回文件/目录列表）。
4． 路径检验（避免报错）：
。路径是否存在：os.path.exists（路径）；
。是否为文件：os.path.isfile（路径）；
。是否为目录：os.path.isdir（路径）。
5.关键提醒：删除操作不可逆，建议先判断路径存在性再操作。
'''