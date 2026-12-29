import math
import copy

class WeightedAdjacencyMatrix:
    __slots__ = ['_W']
    def __init__(self, size):
        """初始化具有大小节点的加权邻接矩阵，图中有大小节点和0条边。
        关键字参数：
        size -- 图中节点的数量。
        """
        self._W = list()  # the list of lists
        for i in range(size):
            row_i = list()
            for j in range(size):
                if i == j:  # diagonal
                    row_i.append(0)
                else:  # anything else
                    row_i.append(math.inf)
            self._W.append(row_i)

    def add_edge(self, u, v, weight):
        """添加从u到v的有向边，带有指定的权重。
        关键字参数：
        u -- 源顶点的ID（从0开始的索引）
        v -- 目标顶点的ID（从0开始的索引）
        weight -- 边的权重
        """
        self._W[u][v] = weight

    def floyd_warshall(self):
        """Floyd Warshall算法用于计算所有节点对之间的最短路径。
        返回一个矩阵D，其中包含所有节点对之间的最短路径的权重。
        此方法不会改变图本身的权重矩阵。
        额外的学分版本：返回一个元组（D，P），其中D是包含所有节点对之间的最短路径权重的矩阵，P是前任矩阵。
        """
        D = copy.deepcopy(self._W)
        n = len(D)

        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if D[i][j] > D[i][k] + D[k][j]:
                        D[i][j] = D[i][k] + D[k][j]
        return D

def haversine_distance(lat1, lng1, lat2, lng2):
    """计算两点之间的经纬度哈弗辛距离。
    关键字参数：
    lat1 -- 第一个点的纬度
    lng1 -- 第一个点的经度
    lat2 -- 第二个点的纬度
    lng2 -- 第二个点的经度
    返回哈弗辛距离（单位：米）。
    """
    R = 6371000  # 地球半径，单位米
    phi_1 = math.radians(lat1)
    phi_2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lng2 - lng1)
    a = math.sin(delta_phi / 2) * math.sin(delta_phi / 2) + math.cos(phi_1) * math.cos(phi_2) * math.sin(
        delta_lambda / 2) * math.sin(delta_lambda / 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    d = R * c
    return d

def parse_highway_graph_data(filename):
    """解析高速公路图文件并返回一个WeightedAdjacencyMatrix对象。
    关键字参数：
    filename -- 文件名。
    返回一个WeightedAdjacencyMatrix对象。
    """
    latList = list()  # list of V latitudes
    lngList = list()  # list of V longitudes
    edgeList = list()  # list of tuples with E from-to values
    V, E = 0, 0
    with open(filename) as f:
        f.readline()  # 跳过第一行
        VE = f.readline().split(' ')
        V, E = VE[0], VE[1]
        for line in f:
            for i in range(0, int(V)):
                IDLatLong = line.split(' ')
                lat = float(IDLatLong[1])
                latList.append(lat)  # vertex ID is i, lat[i] is latitude
                lng = float(IDLatLong[2])
                lngList.append(lng)  # vertex ID is i, lng[i] is longitude
                line = f.readline()
            for j in range(0, int(E)):
                fromTo = line.split(' ')
                edgeList.append((fromTo[0], fromTo[1]))
                line = f.readline()

    G = WeightedAdjacencyMatrix(int(V))
    for i in range(0, len(edgeList)):
        v1 = int(edgeList[i][0])
        v2 = int(edgeList[i][1])
        weight = haversine_distance(latList[v1], lngList[v1], latList[v2], lngList[v2])
        G.add_edge(v1, v2, weight)
        G.add_edge(v2, v1, weight)
    return G

def test_with_your_own_graphs():
    m = WeightedAdjacencyMatrix(4)  # 使用inf权重初始化WeightedAdjancencyMatrix（除了对角线，对角线权重为0）
    m.add_edge(1, 3, 5)
    m.add_edge(0, 1, 2)
    m.add_edge(0, 2, 4)
    m.add_edge(1, 2, -1)
    m.add_edge(3, 2, 6)
    m.add_edge(3, 0, 4)
    D = m.floyd_warshall()
    print("Weighted Adjacency Matrix")
    for i in range(len(D)):
        for j in range(len(D)):
            print(D[i][j], '\t', end=' ')
        print()

def test_with_highway_graph(L):
    G = parse_highway_graph_data('aruba.txt')  # 文件名放在这一行
    D = G.floyd_warshall()
    for i in range(len(D)):
        for j in range(len(D)):
            print(i, j, D[i][j], D[j][i], sep='\t')

if __name__ == "__main__":
    '''
        阿鲁巴的图有28个顶点
    '''
    L = []
    for x in range(28):
        for y in range(28):
            L.append((x, y))
    test_with_highway_graph(L)
