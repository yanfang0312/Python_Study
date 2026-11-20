# 进程
# 引言：进程是 Python 中弥补线程短板的“重量级多任务方案”——
# 之前学的线程虽属轻量级多任务，但因共享资源易引发竞争，且受 GIL（全局解释器锁）限制，
# 就算电脑是多核 CPU，也没法让所有核心一起发力，就像一群人挤着用一套工具，又慢又容易起冲突。
# 而进程不同，每个进程都拥有独立的资源空间，彼此互不干扰，能彻底突破GIL 束缚，让多核 CPU 各自全力运转。
# 学会进程，能摆脱线程在多核利用上的局限，轻松应对大规模数值计算、复杂算法运算等CPU 密集型任务，
# 让程序在多核环境下发挥最大算力，大幅提升计算效率。

# 1.认识进程
# 1.1.什么是进程？
# 进程是“正在运行的程序”，比如打开微信、浏览器、Python 脚本，都会创建一个进程。
# 操作系统会给每个进程分配独立的内存、CPU 等资源，进程之间互不干扰—
# 就像多个独立的房子，每个房子有自己的家具（资源），房子之间互不影响。

# 1.2. 进程 vs 线程（核心区别，必记！）
# 对比维度 进程                             线程
# 资源分配 独立资源空间（内存、CPU），资源占用多   共享进程资源，资源占用少
# 通信难度 需专门通信机制（如队列），难度高        共享全局变量，通信方便
# 执行效率 创建 /切换成本高，效率低              创建/切换成本低，效率高
# 多核利用 支持真正并行，充分利用多核CPU          受 GIL 限制，多核利用率低
# 稳定性 一个进程崩溃不影响其他进程，稳定性高      一个线程崩溃可能导致整个进程崩溃
# 适用场景 CPU 密集型任务（大量计算）            I/O密集型任务（文件读写、网络请求）

# 1.3.进程的 5 种状态（了解即可）
# 进程在运行过程中会经历多种状态，由操作系统调度：
# 1.新建态：进程刚被创建，但尚未完成初始化，未进入就绪队列（比如双击软件启动）；
# 2.就绪态：具备执行条件，等待 CPU 调度（比如打开多个应用程序，但CPU 同一时间只能执行一个进程，其他进程便在就绪队列中排队等待）；
# 3.运行态：CPU 正在执行进程的功能（比如视频播放器正在解码视频）；
# 4.阻塞态：等待某个外部事件发生（比如软件等待用户输入密码）；
# 5.终止态：进程执行完毕或被强制关闭（比如关闭软件）。


# 2.进程基础：创建与启动进程
# Python 通过 ：multiprocessing 模块的 Process 类创建进程，步骤和线程类似，但要注意进程的独立特性。
# 2.1. 基础用法
# 示例：无参数进程
import multiprocessing
import time

# 任务1：唱歌
def sing():
    print("我在唱歌～")
    time.sleep(2)
    print("唱完歌了")

# 任务2：跳舞
def dance():
    print("我在跳舞～")
    time.sleep(2)
    print("跳完舞了")

if __name__ == '__main__':
    # 1.创建子进程（target指定任务函数）   进程创建成本比先线程高
    p1 = multiprocessing.Process(target=sing)
    p2 = multiprocessing.Process(target=dance)

    # 2.启动子进程（两个进程并行执行）
    p1.start()
    p2.start()

# 运行结果（耗时~2秒，并行执行，顺序不确定）：

# 2.2.进阶用法：给进程传参 + 进程属性
# 进程传参和线程一样，用 args（元组）或 kwErgs（字典）；
# 还能通过属性查看进程信息（如进程 ID、名称）。

# 示例：
# 带参数的任务函数
import time
import os
from multiprocessing import Process

def sing(name, age):
    print(f'{age}岁的{name}在唱歌')
    time.sleep(2)
    # 查看当前进程id：os.getpid（）
    # 查看当前进程父进程id：os.getppid（）
    print(f"唱歌进程ID：{os.getpid()}，父进程ID：{os.getppid()}")

def dance(name):
    print(f'{name}在跳舞')
    time.sleep(2)
    print(f"跳舞进程ID：{os.getpid()}，父进程ID：{os.getppid()}")

if __name__ == '__main__':
    # 创建子进程时传参
    p1 = Process(target=sing, args=("fy", 18))
    p2 = Process(target=dance, kwargs={"name": "yan"})

    # 启动子进程
    p1.start()
    p2.start()
    print(f'p2进程存活状态：{p2.is_alive()}')

    # 主进程等待子进程执行结束（阻塞主进程，和线程的join方法一致）p1.join()
    p1.join()
    p2.join()

    # 查看进程属性
    print(f'p2进程名称：{p2.name}')
    print(f'p2进程id：{p2.pid}')   # 进程的唯一标识
    print(f'p2进程存活状态：{p2.is_alive()}')   # 进程结束后，存活状态为False

    print(f'主进程ID；{os.getpid()}')

# 2.3.关键特性：进程间不共享全局资源
# 和线程不同，进程有独立的资源空间，全局变量不会被多个进程共享 ——每个进程会复制一份全局变量，修改后互不影响。

from multiprocessing import Process
# 全局变量
count = 0

# 任务函数
def add_count():
    global count # 声明使用全局变量
    count += 100
    print(f"子进程执行后：count={count}")   # 每个进程的count是独立副本

if __name__ == "__main__":
    print(f'主进程初始count={count}')
    # 创建2个子进程
    p1 = Process (target=add_count)
    p2 = Process (target=add_count)
    # 启动子进程
    p1.start()
    p2.start()
    # 主进程等待子进程执行结束
    p1.join()
    p2.join()
    print(f'主进程最终count={count}')



# 3.进程间通信：Queue 队列（核心方案）
# 进程间不共享资源，需通过专门机制通信，multiprocessing. Queue（队列）是最常用的方式——
# 先进先出（FIFO），支持多进程安全传递数据。
# 3.1.Queue 队列的基本用法
# 队列就像“共享信箱”，一个进程往信箱里放数据（入队），另一个进程从信箱里取数据（出队）。
# 核心方法：
# • put（item）：将数据入队（存数据），如果队列满了，会阻塞等待；
# • get（）：将数据出队（取数据），如果队列为空，会阻塞等待；
# • empty（）：判断队列是否空（返回 True/False）；
# • q.ful1（）：判断队列是否已满（返回 True/False）；
# qsize（）：获取队列中数据的个数。
# 示例：
from multiprocessing import Queue

# 创建队列（可指定最大容量，默认为O，表示无限制）
q = Queue(maxsize=3) # 最大容量为3，最多存3条数据

# 入队（存数据）
q.put('苹果')
q.put(100)
q.put (True)
# q.put ('香蕉')   # 队列已满，会阻塞等待，直到有空间为止

# 判断队列是否已满
print('队列是否已满：', q.full())

# *查看队列数据量
# *print('队列数据量：', q.qsize())



# 需求：用队列实现”生产进程“和”消费进程“间的通信
# 生产进程：往队列里存数据
# *from multiprocessing import Process, Queue
from multiprocessing import Process, Manager
import time

def producer (q):   # 传入队列对象
    for i in range(5):
        data = f'数据{i}'
        q.put(data)
        print(f'生产进程：存入{data}, 队列大小{q.qsize()}')
        time.sleep(0.5)   # 模拟生产耗时

# 消费进程：从队列里取数据
def consumer (q):
    while True:
        # 队列为空，退出循环
        if q.empty():
            break
        # 从队列里取数据
        data = q.get()
        print(f"消费进程：取出{data}，队列大小{q.qsize()}")
        time.sleep(1)   # 模拟消费耗时

# *if __name__ == '__main__':
#     # 创建队列对象
#     q = Queue()   # 默认容量为0，表示无容量限制
#     # 创建子进程
#     p1 = Process(target = producer, args = (q,))
#     p2 = Process(target = consumer, args = (q,))
#
#     # 启动子进程
#     p1.start()
#     p2.start()

if __name__ == '__main__':
    with Manager() as manager:          # Manager 必须用 with 保证存活
        # 创建队列对象
        q = manager.Queue()             # 关键：用 manager.Queue() 而不是 Queue()
        # 创建子进程
        p1 = Process(target=producer, args=(q,))
        p2 = Process(target=consumer, args=(q,))
        # 启动子进程
        p1.start()
        p1.join()   # 等待生产进程完成所有数据存入
        print('所有数据生产完毕，开始消费')
        p2.start()
        p2.join()
        print('所有生产和消费完成')



# 4.进程池：高效管理多个进程
# 如果需要创建几十个、上百个进程，逐个创建会很繁琐，还会浪费资源。
# 进程池能预先创建固定数量的进程，重复利用，高效处理大量任务。
# 4.1.什么是进程池？
# 进程池就像“工厂的生产线”：预先开 3条生产线（进程），有10个任务时，3条生产线同时处理，
# 完成一个任务后接着处理下一个，不用为每个任务新建生产线，节省资源。
# 4.2. 进程池的核心方法
# •Pool（n）：创建进程池，n为最大进程数（同时执行的任务数）；
# •apply_async（func，arks）：异步提交任务（主进程不等待，效率高）；
# •close（）：关闭进程池，不再接受新任务；
# •join（）：阻塞主进程，等待进程池所有任务完成（必须在close（）后调用）；
# •get（）：获取异步任务的返回结果。
# 示例：用进程池处理批量任务



# 需求：用进程池处理7个计算任务，每个任务耗时约2秒，进程池大小设为3（模拟3核cpu）
# 任务函数：计算数字的3倍，返回结果（模拟cpu密集型任务）
from multiprocessing import Pool, cpu_count
import time

def calculate (num):
    print(f"处理任务：{num} >>> {num* 3}")
    time.sleep (2)   # 模拟计算耗时
    return num * 3

if __name__ == '__main__':
    # print(cpu_count()) # 获取CPU核数 8
    # 创建进程池
    p = Pool(3)

    result = []
    # 异步提交 7个任务到进程池
    for i in range(7):
        res = p.apply_async(calculate, args=(i,))   #同步（先烧开水，再泡面）& 异步（边泡面边追剧）I
        # 保存任务结果对象
        result.append(res)

    # 关闭进程池，不再接收新的任务
    p.close()

    # 等待所有任务完成
    p.join()

    # 获取所有任务的返回结果
    print('\n所有任务的返回结果：')
    for res in result:
        print(res.get())   #获取结果 res.get（）阻塞等待任务完成，直到拿到结果

"""
核心总结
1. 进程核心：独立资源空间，支持多核并行，适合CPU 密集型任务。
2. 进程创建：multiprocessing.Process（target=任务，args=元组参数），启动用 start（）。
3．关键特性：
。不共享全局资源，需通过 Queue 等机制通信；
。进程属性：name（名称）、pid（进程 ID）、is_alive（）（是否存活）。
4. 进程通信：Queue 队列是首选，put（）入队、get（）出队，线程/ 进程安全。
5.进程池：
。适合大量任务，Pool（n）创建，最大进程数 n 建议等于 CPU 核心数；
。异步提交用 apply_async（），关闭用 close（），等待完成用 join（）。
6. 选型技巧：
。I/O密集型（文件读写、网络请求）一 用线程；
。CPU 密集型（大量计算） 用进程/进程池。
"""









