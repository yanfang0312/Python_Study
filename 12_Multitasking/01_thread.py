# 线程
# 引言：平时写的 Python 程序大多是“单任务模式”——做完一件事再做另一件，
# 就像先从头到尾唱完一首歌，再开始跳舞，全程只能专注于一件事，效率偏低。
# 而线程，正是让程序拥有“一心多用”能力的工具：它能社程序同时推进多个任务，
# 就像人可以边唱歌边跳舞，多个操作并行进行，充分调动CPU资源。
# 学会线程，能摆脱单任务的效率束缚，轻松应对多IO操作、多请求处理等场景，大幅提升程序运行效率。

# 1.多任务：同一时间做多个事
# 1.1.什么是多任务？
import time

def sing():
    print("我在唱歌")
    time.sleep(2) # 模拟唱歌耗时2秒（IO操作，比如等待音频播放）
    print("唱完歌了")

def dance():
    print("我在跳舞")
    time.sleep(2) # 模拟跳舞耗时2秒（IO操作，比如等待音频播放）
    print("跳完舞了")

# 单任务执行：先唱歌再跳舞
print('单任务执行（耗时4秒）')
start = time.time() # 记录开始时间
sing()
dance()
print(f'单任务耗时：{time.time() - start}')

# 后面学多任务后，同样的两个任务，耗时2秒就能完成

# 1.2. 实现方式
# •线程
# •进程
# •协程

# 2. 认识线程：多任务的“最小执行单元〞
# 2.1. 核心概念
# •进程：打开一个程序就会创建一个进程（比如打开微信），是操作系统分配资源的基本单位；
# •线程：进程内的“最小执行单元”（比如微信的聊天、发文件功能），是CPU调度的基本单位；
# •关系：一个进程默认有1个主线程，还能创建多个子线程，线程依附于进程存在，没有进程就没有线程。

# 2.2.线程的核心优势
# •轻量级：创建和切换线程的成本低，比进程更高效；
# •共享资源：同一进程内的线程共享全局变量、文件等资源，通信方便；
# •并发执行：多个线程同时执行，充分利用CPU多核资源。

# 3.线程基础：创建与启动线程
# Python 通过 threading 模块实现多线程，核心是 Thread 类。步骤超简单：
# 导入模块 一 创建线程对象 一 启动线程。
# 3.1. 基础用法
# 示例：无参数线程

import time
import threading
# 任务函数（线程要执行的逻辑）
def sing():
    print("我在唱歌")
    time.sleep(2) # 模拟唱歌耗时2秒（IO操作，比如等待音频播放）
    print("唱完歌了")

def dance():
    print("我在跳舞")
    time.sleep(2) # 模拟跳舞耗时2秒（IO操作，比如等待音频播放）
    print("跳完舞了")

# 程序有的默认是主线程，自己创建的是子线程
if __name__ == '__main__': # windows 系统的要求，避免线程创建时出现重复执行的问题，建议养成习惯加上
    print('多任务执行（耗时2秒）')
    start = time.time()
    # 创建子线程：target指定要执行的任务函数
    t1 = threading.Thread(target=sing)
    t2 = threading.Thread(target=dance)

    # 启动子线程：调用start()，线程开始执行
    t1.start()
    t2.start()

    # 主线程等待子线程执行结束 join
    t1.join()
    t2.join()
    # 等2个子线程都执行完，再计算总耗时（后面会具体讲解join的作用）
    print(f'多任务耗时：{time.time() - start}')


# 3.2.进阶用法
# 如果任务函数需要参数，用args（元组）或kwargs（字典）传参，两种方式按需选择。
# 示例：给线程任务传参数

import time
import threading
# 带参数的任务函数
def sing(song_name):
    print(f'我在唱{song_name}')
    time.sleep(2)
    print('唱完了')

def dance(dance_type, duration):
    print(f'我在跳{dance_type}，要跳{duration}秒 ')
    time.sleep(duration)
    print('跳完了')

if __name__ == '__main__':
    # 创建线程时传参
    # args：元组传位置参数，顺序要对应函数参数，单个元素要加逗号（避免被当作普通对象）
    # 创建子线程
    t1 = threading.Thread(target = sing, args=('七里香',)) # 注意元组单个元素要加逗号

    # t2 = threading.Thread(target=dance, args=('街舞', 2))
    # kwargs：字典传关键字参数，key 对应函数参数名称
    t2 = threading.Thread(target= dance, kwargs={'dance_type':'街舞','duration': 2 })

    # 启动子线程
    t1.start()
    t2.start()

# 3.3. 关键特性：线程执行是无序的
# 线程的执行顺序由CPU调度决定，不是创建顺序，每次运行结果可能不同。
# 任务：打印数字
import time
import threading

def print_num(num):
    time.sleep(0.1) # 模拟轻微耗时，让cpu调度更明显
    print(f'线程{num}:打印数字{num}')

if __name__ == '__main__':
    #创建子线程
    for i in range(1,4):
        t = threading.Thread(target=print_num, args=(i,))
        # 启动子线程
        t.start()


# 4.线程的核心问题：共享资源与资源竞争
# 4.1.线程共享全局资源
# 同一进程内的线程会共享全局变量、文件等资源，这是线程的优势，但也会带来问题。
# 示例：

# 全局变量（共享资源）
count = 0

import time
import threading

# 任务1:加法计算
def add_count():
    global count # 声明全局变量
    print(f"线程1：当前count={count}")
    time.sleep(1) # 模拟耗时操作
    count += 1
    print(f"线程1：count加1后={count}")

# 任务2:减法计算
def sub_count():
    global count
    print(f"线程2：当前count={count}")
    time.sleep(1) # 模拟耗时操作
    count -= 1
    print(f"线程2：count减1后={count}")

if __name__ == '__main__':
    # 创建子线程
    t1 = threading.Thread(target=add_count)
    t2 = threading.Thread(target=sub_count)

    # 启动子线程
    t1.start()
    t2.start()


# 4.2.资源竞争：多个线程修改共享资源
# 当多个线程同时修改同一个共享资源（比如全局变量），会导致数据错误，这就是“资源竞争”。

import threading

count = 0

#任务：给count 加1（执行1000万次）def add_count() :
def add_count():
    global count # 声明全局变量
    for _ in range(1000000):
        count += 1   # 读取count值 --> 加 1 --> 写回count
    print(f'执行后count: {count}')

if __name__ == '__main__':
    # 创建2个子线程，同时修改count
    t1 = threading.Thread(target=add_count)
    t2 = threading.Thread(target=add_count)
    # 启动子线程
    t1.start()
    t2.start()

# 执行后count: 1302452
# 执行后count: 2000000

# t1读取count=100 但还没来得及加1，此时t2线程开始执行，读取count=100，加1，写回count=101，然后t1又加
# ---> t1，t2进程出现资源竞争，第一个count是: 1302452
# 也可能会导致两次加1只生效了1次，这就是所谓的丢失更新 （只是“可能发生”的一种交错，不是每次一定发生）
# 这次最终得到 2000000，说明这次运行中所有 +1 都生效了，出现了资源竞争，好在没有造成最终丢失。


# 5.线程同步：解决资源竟争的两种方案
# 线程同步是让多个线程按顺序执行，避免资源竞争，常用两种方式：join（线程等待）和 互斥锁。
# 5.1．方案 1：join 线程等待
# 让主线程或其他线程等待目标线程执行完毕后，再继续执行，适合“先执行 A 再执行 B” 的场景。
# 示例：
import threading

count = 0

#任务：给count 加1（执行1000万次）def add_count() :
def add_count():
    global count # 声明全局变量
    for _ in range(1000000):
        count += 1   # 读取count值 --> 加 1 --> 写回count
    print(f'执行后count: {count}')

if __name__ == '__main__':
    # 创建2个子线程，同时修改count
    t1 = threading.Thread(target=add_count)
    t2 = threading.Thread(target=add_count)

    # 启动子线程
    t1.start()
    # 启动 t1 线程之后，等待t1执行完再启动t2
    t1.join() # 等待子线程t1执行结束
    t2.start()
    t2.join() # 等待子线程t2执行结束

# 执行后count: 1000000
# 执行后count: 2000000

# 弊端：失去了多任务并发的优势，总耗时会变成两个线程的时间之和，适合对执行顺序有要求的场景（先写后读），
# 不适合追求效率的场景

# 5.2. 方案2：互斥锁（Lock）
# 互斥锁能保证“同一时间只有一个线程能操作共享资源”，就像公共厕所的门锁——
# 有人用的时候锁上，用完再解锁，其他人才能用。

import threading

count = 0

#创建互斥锁对像
lock = threading.Lock()

#任务：给count 加1（执行1000万次）def add_count() :
def add_count():
    global count
    # 1.上锁：获取锁，没有获取到就阻塞（等待）】
    lock.acquire()
    try:                                # try finally 保证即便代码报错，也能解锁，锁避免死锁
        for _ in range(1000000):
            count += 1
    finally:
        # 2.解锁：必须释放锁（否则会死锁）
        lock.release()
    print(f'执行后count: {count}')

if __name__ == '__main__':
    # 创建2个子线程，同时修改count
    t1 = threading.Thread(target=add_count)
    t2 = threading.Thread(target=add_count)

    # 启动子线程
    t1.start()
    t2.start()


# 关键注意：避免死锁！
# 死锁是多线程的致命问题 —— 两个线程互相等待对方释放锁，导致永远阻塞

# 避坑指南
# •上锁后必须解锁：用 try，finally 确保解锁，避免程序出错导致锁未释放；
# •减少锁的范围：只给“修改共享资源的代码块”上锁，不要给整个函数上锁（影响效率）；
# •避免多把锁嵌套：尽量用一把锁解决问题，多锁嵌套容易导致死锁。
# •给锁设置超时时间：用 lock.acquire（timeout=5），超时后放弃获取锁，避免无限等待。



"""
核心总结
1.线程核心：实现多任务并发，轻量级、共享资源、CPU 调度执行（无序）。
2.线程创建：
    导入threading模块，然后通过threading模块当中的THREAD类，实例化的时候传参以创建线程
    threading.Thread（target=任务函数，args=元组参数，kwargs=字典参数），
    启动用 start（）
3.关键问题：
共享资源：同一进程的线程共享全局变量，通信方便；
资源竞争：多个线程同时修改共享资源，导致数据错误
4.解决方案：
join（）：线程等待，适合“先A 后B” 的顺序执行；
互斥锁（Lock）：
    acquire（）上锁， release（）解锁，确保同一时间只有一个线程操作共享盗源
5．避坑要点：
。线程执行无序，不依赖创建顺序；
。互斥锁必须成对使用，避免死锁；
。数据修改用锁，数据读取不用锁（只读不会冲突）。
"""