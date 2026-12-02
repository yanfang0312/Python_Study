import os

folder = "" # 要处理的文件夹

# 列出文件夹里所有文件，并排序
files = os.listdir(folder)
files.sort()

# 只要文件
result = []
for f in files:
    full_path = os.path.join(folder, f)
    if os.path.isfile(full_path):
        result.append(f)
files = result

# 逐个重命名
for i, old_name in enumerate(files, start=1):
    # 取原扩展名，比如 .txt
    ext = os.path.splitext(old_name)[1]

    # 新名字：1.txt、2.txt...
    new_name = f"{i}{ext}"

    # 拼完整路径
    old_path = os.path.join(folder, old_name)
    new_path = os.path.join(folder, new_name)

    # 改名
    os.rename(old_path, new_path)

    print(f"{old_name}  ->  {new_name}")