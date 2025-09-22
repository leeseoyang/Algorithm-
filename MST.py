import heapq
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import Circle
import numpy as np

class PrimMST:
    def __init__(self, adjacency_matrix):
        self.graph = adjacency_matrix
        self.vertices = len(adjacency_matrix)
        self.mst_edges = []
        self.mst_cost = 0
        
    def prim_algorithm(self, start_vertex=0):
        # 방문한 정점들을 추적
        visited = [False] * self.vertices
        # 최소 힙 (가중치, 시작점, 끝점)
        min_heap = []
        
        # 시작 정점을 방문 처리
        visited[start_vertex] = True
        
        # 시작 정점과 연결된 모든 간선을 힙에 추가
        for i in range(self.vertices):
            if self.graph[start_vertex][i] != 0 and self.graph[start_vertex][i] != 999:
                heapq.heappush(min_heap, (self.graph[start_vertex][i], start_vertex, i))
        
        steps = []  # 각 단계를 저장
        
        while min_heap and len(self.mst_edges) < self.vertices - 1:
            weight, u, v = heapq.heappop(min_heap)
            
            # 이미 방문한 정점이면 건너뛰기
            if visited[v]:
                continue
            
            # MST에 간선 추가
            self.mst_edges.append((u, v, weight))
            self.mst_cost += weight
            visited[v] = True
            
            # 현재 단계 저장
            steps.append({
                'edges': self.mst_edges.copy(),
                'visited': visited.copy(),
                'current_edge': (u, v, weight)
            })
            
            # 새로 추가된 정점과 연결된 간선들을 힙에 추가
            for i in range(self.vertices):
                if not visited[i] and self.graph[v][i] != 0 and self.graph[v][i] != 999:
                    heapq.heappush(min_heap, (self.graph[v][i], v, i))
        
        return steps
    
    def visualize_steps(self, steps):
        # 그래프 위치 설정 (이미지와 유사하게)
        pos = {
            0: (0, 1),    # a
            1: (1, 1),    # b  
            2: (2, 1),    # c
            3: (1, 0.3),  # g
            4: (2, 0),    # d
            5: (0, 0),    # f
            6: (1, 0)     # e
        }
        
        node_labels = {0: 'a', 1: 'b', 2: 'c', 3: 'g', 4: 'd', 5: 'f', 6: 'e'}
        
        # 전체 그래프 생성
        G = nx.Graph()
        for i in range(self.vertices):
            for j in range(i+1, self.vertices):
                if self.graph[i][j] != 0 and self.graph[i][j] != 999:
                    G.add_edge(i, j, weight=self.graph[i][j])
        
        # 각 단계별 시각화
        fig, axes = plt.subplots(2, 4, figsize=(16, 8))
        fig.suptitle("Prim's MST Algorithm Steps", fontsize=16)
        
        axes = axes.flatten()
        
        # 초기 상태 (시작 정점만 선택)
        ax = axes[0]
        ax.set_title("Step 0: Start with vertex 'a'")
        nx.draw_networkx_nodes(G, pos, node_color=['red' if i == 0 else 'lightblue' 
                                                  for i in range(self.vertices)], ax=ax)
        nx.draw_networkx_labels(G, pos, node_labels, ax=ax)
        nx.draw_networkx_edges(G, pos, edge_color='lightgray', ax=ax)
        edge_labels = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels, ax=ax)
        ax.set_aspect('equal')
        
        # 각 단계별 MST 구성 과정
        for i, step in enumerate(steps[:7]): 
            ax = axes[i+1]
            ax.set_title(f"Step {i+1}: Add edge {node_labels[step['current_edge'][0]]}-{node_labels[step['current_edge'][1]]} (weight: {step['current_edge'][2]})")
            
            # 노드 색칠 방문한 노드는 빨간색
            node_colors = ['red' if step['visited'][j] else 'lightblue' 
                          for j in range(self.vertices)]
            nx.draw_networkx_nodes(G, pos, node_color=node_colors, ax=ax)
            nx.draw_networkx_labels(G, pos, node_labels, ax=ax)
            
            # 모든 간선을 연한 회색
            nx.draw_networkx_edges(G, pos, edge_color='lightgray', ax=ax)
            
            # MST 간선들을 파란색
            mst_edges = [(edge[0], edge[1]) for edge in step['edges']]
            nx.draw_networkx_edges(G, pos, edgelist=mst_edges, 
                                 edge_color='blue', width=3, ax=ax)
            
            # 현재 추가된 간선을 빨간색
            current_edge = (step['current_edge'][0], step['current_edge'][1])
            nx.draw_networkx_edges(G, pos, edgelist=[current_edge], 
                                 edge_color='red', width=4, ax=ax)
            
            edge_labels = nx.get_edge_attributes(G, 'weight')
            nx.draw_networkx_edge_labels(G, pos, edge_labels, ax=ax)
            ax.set_aspect('equal')
        
        # 빈 subplot 숨기기
        for i in range(len(steps)+1, len(axes)):
            axes[i].set_visible(False)
        
        plt.tight_layout()
        plt.show()
    
    def print_result(self):
        print("Minimum Spanning Tree:")
        print("Edges in MST:")
        node_labels = {0: 'a', 1: 'b', 2: 'c', 3: 'g', 4: 'd', 5: 'f', 6: 'e'}
        total_weight = 0
        for u, v, weight in self.mst_edges:
            print(f"{node_labels[u]} -- {node_labels[v]} : {weight}")
            total_weight += weight
        print(f"Total weight of MST: {total_weight}")

# 이미지의 인접 행렬 (999는 무한대를 의미)
adjacency_matrix = [
    [0,   29,  999, 999, 999, 10,  999],  # a
    [29,  0,   16,  999, 999, 999, 15],   # b
    [999, 16,  0,   12,  999, 999, 999],  # c
    [999, 999, 12,  0,   22,  999, 18],   # g
    [999, 999, 999, 22,  0,   27,  25],   # d
    [10,  999, 999, 999, 27,  0,   999],  # f
    [999, 15,  999, 18,  25,  999, 0]     # e
]

# MST 알고리즘 실행
mst = PrimMST(adjacency_matrix)
steps = mst.prim_algorithm(start_vertex=0)  # 'a'부터 시작

# 결과 출력
mst.print_result()

# 시각화 (matplotlib 설치 필요)
try:
    mst.visualize_steps(steps)
except ImportError:
    print("시각화를 위해서는 matplotlib와 networkx 설치가 필요합니다.")
    print("pip install matplotlib networkx")