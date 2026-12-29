import random  # 导入随机数模块
import sys  # 导入系统模块
import time  # 导入时间模块
from multiprocessing import Process, Array, Queue  # 导入多进程相关模块
from threading import Lock, Thread  # 导入线程相关模块
import math  # 导入数学模块

numThreads = 4  # 并行线程数

"""
W = 权重矩阵 (w(i,j))
n = |V|
V = {1, ..., n}
i = 起始顶点
j = 终止顶点
P = 最短路径
d[k][i][j] = 通过 k 个中间顶点从 i 到 j 的路径权重
如果 k = 0，则 d[i][j][k] = w[i][j]
如果 k > 0，则 d[i][j][k] = min(d[i][j][k-1], (d[k-1][i][j], d[k-1][i][k] + d[k-1][k][j]))

对于 pi：
如果 d[k-1][i][j] <= d[k-1][i][k] + d[k-1][k][j]，则 pi[k][i][j] = pi[k-1][i][j]
如果 d[k-1][i][j] > d[k-1][i][k] + d[k-1][k][j]，则 pi[k][i][j] = pi[k-1][k][j]
"""

def weight_serial(size):
    """生成权重矩阵"""
    dd = []
    for i in range(size):
        ddd = []
        for j in range(size):
            if i == j:
                ddd.append(0)
            else:
                ddd.append(random.randint(2, 30))
        dd.append(ddd)
    return dd

def pi_start_serial(weights, size):
    """生成初始 pi 矩阵"""
    dd = []
    for i in range(size):
        ddd = []
        for j in range(size):
            if i == j or weights[i][j] == sys.maxsize:
                ddd.append(None)
            elif i != j and weights[i][j] < sys.maxsize:
                ddd.append(i)
            else:
                ddd.append(-1)
        dd.append(ddd)
    return dd

def dist_serial(weights, size):
    """生成初始 d 矩阵"""
    d = [[[(0 if __ == ___ else int(sys.maxsize)) for __ in range(size)] for __ in range(size)] for ___ in range(size)]
    d[0] = list(weights)
    return d

def pi_serial(weights, size):
    """生成初始 pi 矩阵"""
    d = [[[(None if __ == ___ else 0) for __ in range(size)] for __ in range(size)] for ___ in range(size)]
    d[0] = list(pi_start_serial(weights, size))
    return d

def floyd_serial(weights, size):
    """串行 Floyd-Warshall 算法"""
    d = dist_serial(weights, size)
    p = pi_serial(weights, size)

    for k in range(1, size):
        for i in range(size):
            for j in range(size):
                d[k][i][j] = min(d[k - 1][i][j], d[k - 1][i][k] + d[k - 1][k][j])
                if d[k - 1][i][j] <= d[k - 1][i][k] + d[k - 1][k][j]:
                    p[k][i][j] = p[k - 1][i][j]
                else:
                    p[k][i][j] = p[k - 1][k][j]
    return d, p

def min_p_parallel(dist, pi, k, ir, size, queue):
    """并行计算 Floyd-Warshall 中的最小路径"""
    darr = []
    parr = []
    for i in ir:
        darr.append([(min(dist[i][j], dist[i][k] + dist[k][j])) for j in range(size)])
        parr.append([(pi[i][j] if dist[i][j] <= dist[i][k] + dist[k][j] else pi[k][j]) for j in range(size)])

    queue.put((ir, darr, parr))

def floyd_parallel(weights, size):
    """并行 Floyd-Warshall 算法"""
    dist = dist_serial(weights, size)
    pi = pi_serial(weights, size)
    for k in range(1, size):
        thr = []
        queue = Queue()
        for pro in range(numThreads):
            imin = math.floor(pro * (size / numThreads))
            imax = math.floor((pro + 1) * (size / numThreads))
            ir = range(imin, imax)
            t = Process(target=min_p_parallel, args=(dist[k - 1], pi[k - 1], k, ir, size, queue), daemon=True).start()
            thr.append(t)

        for t in thr:
            try:
                t.join()
            except AttributeError:
                pass

        for v in range(numThreads):
            veci, vecd, vecp = queue.get()
            ct = 0
            for i in veci:
                dist[k][i] = list(vecd[ct])
                pi[k][i] = list(vecp[ct])
                ct += 1
    return dist, pi

if __name__ == "__main__":
    fis = open('serial.txt', 'a')
    fip = open('parallel.txt', 'a')
    for n in range(24, 460, 24):
        w = weight_serial(n)

        start = time.process_time()
        ds, ps = floyd_serial(w, n)
        end = time.process_time()
        fis.write('For %s: Elapsed time: %ss\n' % (n, str(end-start)))
        print('S: For %s: Elapsed time: %ss' % (n, str(end-start)))

        for numThreads in [1, 2, 3, 4, 6, 8]:
            start = time.process_time()
            dp, pp = floyd_parallel(w, n)
            end = time.process_time()
            fip.write('For %s with %s threads: Elapsed time: %ss\n' % (n, numThreads, str(end-start)))
            print('P: For %s with %s threads: Elapsed time: %ss' % (n, numThreads, str(end-start)))

            print('Same dist matrix: %s' % (dp == ds))
            print('Same pi matrix: %s' % (pp == ps))

                # print(dist)
                # print(pi)

