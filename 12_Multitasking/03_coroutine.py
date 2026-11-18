# # 协程
# # 引言：协程是 Python 中更轻量的“微线程多任务方案”——线程受GIL 限制跑不快，进程又太占资源，
# # 而协程就像线程里的“灵活小兵”，几乎不耗资源，还能在同一个线程里自己切换任务，完全听程序员的指挥，不用麻烦操作系统帮忙。
# # 虽然它运行在单线程中，却能高效应对网络请求、文件读写等I/O密集型场景 ——
# # 当一个任务等待1/0 时，协程会立刻切换到其他任务，让线程始终保持忙碌，避免资源闲置。
# # 学会协程，能在轻量高效的前提下，进一步突破多任务处理的性能瓶颈。
# from time import time
#
# # 1.认识协程
# # 1.1．什么是协程？
# # 协程就像“一个人同时处理多个任务”——比如你边听音乐（任务1）、边写笔记（任务2）、边等咖啡（任务3）：
# # 听音乐时不用专注，写笔记累了就切换到听音乐，咖啡好了就暂停手头任务去拿，全程只有你一个人（单个线程），
# # 但多个任务并行推进。
# # 协程的核心是“主动切换+状态保存”：任务执行到一定程度，主动保存当前状态（比如写笔记写到第3行），切换到其他任务，
# # 之后还能回到原来的状态继续执行。
#
# # 1.2. 协程 vs 线程 vs 进程（核心区别）
# # 对比维度 协程                         线程                    进程
# # 资源占用 极低（单个线程内切换）          较低（共享进程资源）       极高（独立资源空间）
# # 调度方式 程序员手动/自动切换（无系统开销） 操作系统调度（有系统开销）  操作系统调度（开销最高）
# # 并发能力 极高（支持百万级并发）          中等（受GIL限制）         中等（多核并行但数量有限）
# # 适用场景 I/O 密集型（网络请求、文件读写） I/O密集型（普通并发场景）   CPU 密集型（大量计算）
# # 切换成本 几乎为0（仅保存状态）           较低（切换线程上下文）     极高（切换进程上下文）
# # 竞争问题 无（单线程执行）               有（共享资源）            无（独立资源）
#
# # 1.3. 协程的核心优势
# # 1.轻量级：一个线程可承载上万甚至百万个协程，资源占用远低于线程/进程。
# # 2.高效切换：无操作系统调度开销，切换速度比线程快 10-100倍。
# # 3.无竞争问题：单个线程内执行，无需锁机制，避免资源竞争。
# # 4.高并发：特别适合处理大量 I/O 密集型任务（比如爬虫爬取数干个网页）。
#
# # 2.协程基础：用生成器实现简单协程
# # 协程的底层可以用生成器（带yield的函数）实现，通过 next（）或 send（）方法切换任务，
# # 帮你理解协程的“状态保存与切换〞核心逻辑。
# # ：示例：生成器实现任务切换
#
# # 任务1：唱歌（生成器函数，带yield）
# import time
#
# # 任务1：唱歌（生成器函数，带yield）
# def sing():
#     while True:
#         print("正在唱歌~")
#         yield  # 保存当前状态，暂停执行，切换到其他任务（交出执行权）|
#         time.sleep(1)   # 模拟唱歌耗时
#
# # 任务2：跳舞（生成器函数，带yield）
# def dance():
#     while True:
#         print("正在跳舞~")
#         yield   # 保存当前状态，暂停执行，切换到其他任务（交出执行权）|
#         time.sleep(1)   # 模拟唱歌耗时
#
# if __name__ == '__main__':
#     # 创建生成器对象（本质是协程对象）
#     g1 = sing()
#     g2 = dance()
#
#     # 手动循环切换2个任务
#     for i in range(5):
#         next(g1)    # 切换到唱歌任务，执行到yield暂停
#         next(g2)   # 切换到跳舞任务，执行到yield暂停
#         print('-' * 20)   #分隔每次切换


# # 3.协程工具 1：greenlet（手动切换协程）
# # 生成器实现协程需要手动调用 next（），不够方便。
# # greenlet 是第三方库，提供了 switch（）方法，能更直观地手动切换协程。
# # 3.1. 安装 greenlet >pip install greenlet
# import time
# from greenlet import greenlet
# # 任务1：吃水果
# def eat_fruit():
#     print('准备吃苹果')
#     g2.switch()   # 手动切换到喝水任务
#     time.sleep(1)
#     print('苹果吃完了')
#     g2.switch()   # 再次切换到吃水果任务
#
# # 任务2：喝水
# def drink_water():
#     print('准备喝水...')
#     g1.switch()  # 手动切换到吃水果任务
#     time.sleep(1)
#     print('喝完水了')
#
# if __name__ == '__main__':
#     # 创建 greenlet 协程对象，指定任务函数
#     g1 = greenlet(eat_fruit)
#     g2 = greenlet(drink_water)
#
#     # 启动第一个协程（从吃水果开始）
#     g1.switch()

# # 3.2．greenlet 的优缺点
# # •优点：切换逻辑清晰，比生成器手动切换更简洁；
# # •缺点：需要手动调用 switch（）切换，遇到I/O 阻塞（比如 time.sleep（））不会自动切换，需手动处理。




# # 4.协程工具 2：gevent gevent（自动切换协程，推荐）
# # gevent 是更强大的协程库，基于 greenlet 实现，核心优势是“遇到I/O操作自动切换协程”——
# # 不用手动调用 switch（），极大简化开发，是实际项目中最常用的协程工具。
#
# # 4.1.安装 gevent >pip install gevent
# # 4.2. 核心方法（必记）
# # 方法 作用
# # gevent.spawn(func, *args)        创建协程对象并启动任务
# # gevent.sleep(seconds)            模拟I/O 阻塞（ gevent可识别，触发自动切换）
# # 协程对象.join（）                  阻塞主程序，等待该协程执行完毕
# # gevent.joinall（［协程1，协程2］）  等待多个协程全部执行完毕
# # monkey.patch_all()               打补丁，将 time.sleep（）等系统I/O 函数替换为gevent可识别的版本
#
# import gevent
#
# # 任务1：下载图片
# def download_img(img_name):
#     print(f'Downloading image...{img_name}')
#     gevent.sleep(2)   #模拟I/O阻塞（等待网络响应），触发自动切换
#     print(f'Downloading image successful{img_name}下载完成！')
#
# # 任务2：处理数据
# def download_data(data_name):
#     print(f'Downloading data...{data_name}')
#     gevent.sleep(2)  # 模拟I/0阻塞，触发自动切换
#     print(f'Downloading data successful{data_name}')
#
# if __name__ == '__main__':
#     # 创建协程对象并启动
#     g1 = gevent.spawn(download_img, '风景.jpg')
#     g2 = gevent.spawn(download_img, '用户数据.csv')
#
#     # 等待所有数据执行完毕
#     gevent.joinall([g1, g2])
#     print('所有任务都完成辣~')
#
# # 遇到阻塞就切换到另一个任务，总耗时2秒
#
# # 关键技巧：给程序打补丁（ monkey.patch_a11（））
# # 实际开发中，我们常用time.sleep（）、 time.sleep（）、 requests.get（） 等系统1/O 函数，这些函数
# # 法直接识别，不会触发自动切换。此时需要用 monkey.patch_al1（）打补丁，自动替换这些函数为gevent 兼容版本。
# # 实战示例：打补丁后使用 time.sleep（）

from gevent import monkey

# 打补丁：替换系统I/O函数（建议放在导入其他模块之前）
monkey.patch_all()

import time
import gevent


# 任务函数（用time.sleep（）模拟I/0阻塞）
def task(name):
    for i in range (1, 4):
        print(f'任务{name}开始执行，第{i}次')
        time.sleep(2)  # 被补丁替换为gevent可识别的I/O阻塞，被补丁替换后，会触发自动切换

if __name__ == '__main__':
    # 创建并启动3个协程
    gevent.joinall([
        gevent.spawn(task, "A"),
        gevent.spawn(task, "B"),
        gevent.spawn(task, "C"),
    ])
    print('所有任务执行完毕！')


# 5. 应用场景
# 1.网络爬虫：爬取大量网页时，每个网页请求都是1/0 阻塞（等待响应），协程可同时发起上千个请求，大幅提高爬取效率。
# 2. 异步接口服务：处理大量 HTTP 请求（比如 API接口），等待数据库查询、第三方服务响应时，切换到其他请求，提高并发处理能力。
# 3. 文件批量处理：批量读取/写入多个文件，1/O 等待时切换到其他文件操作，减少等待时间。
# 4. 消息队列消费：同时消费多个消息队列的消息，1/0 阻塞时切换消费其他队列，提高消费效率。


"""
核心总结
1.协程本质：单个线程内的工状态保存+主动切换”，轻量级多任务方案。
2. 核心优势：资源占用极低、切换高效、无锁竞争、支持高并发（I/O密集型）。
3．实现方式：
。基础：生成器（yield ），手动切换，适合理解原理；
。工具1：greenlet，手动 switch（）切换，逻辑清晰；
。工具2: gevent（推荐），自动切换 I/O 阻塞任务， monkey.patch_a11（）打补丁兼容系统函数。
4．关键方法：
。gevent.spawn（）：创建协程；
。gevent.joinall（）：等待多个协程；
。monkey.patch_all（）：兼容系统 I/O 函数。
5．选择技巧：
。I/O 密集型、高并发场景一协程（gevent）；
。CPU 密集型场景 一> 进程/进程池；
。普通并发场景 一> 线程。
"""











