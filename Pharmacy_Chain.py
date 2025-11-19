import networkx as nx
import matplotlib.pyplot as plt
import random
import math
import heapq

nodes = [
    'Base (Pondok Mutiara Sidoarjo)', 'Apotek K24 Jati Sidoarjo', 'Apotek K24 Pondok Jati Sidoarjo',
    'Apotek Kimia Farma 180 Pahlawan', 'Apotek Kimia Farma Diponegoro', 'Forza Apotik', 'Apotek Morinda',
    'Apotik Tujuh', 'Apotik Sri Mentari', 'Apotek Gama', 'Viva Apotek Bluru Kidul', 'Apotek Nurmi', 'Apotek Tawang'
]

graph = {
    'Base (Pondok Mutiara Sidoarjo)': [
        ('Apotek K24 Jati Sidoarjo', 0.75),
        ('Apotek K24 Pondok Jati Sidoarjo', 2.1),
        ('Apotek Kimia Farma 180 Pahlawan', 2.3),
        ('Apotek Kimia Farma Diponegoro', 3.9),
        ('Forza Apotik', 2.7),
        ('Apotek Morinda', 4.3),
        ('Apotik Tujuh', 3.5),
        ('Apotik Sri Mentari', 4.5),
        ('Apotek Gama', 3.6),
        ('Viva Apotek Bluru Kidul', 4.5),
        ('Apotek Nurmi', 6.6),
        ('Apotek Tawang', 3.0)
    ],
    'Apotek K24 Jati Sidoarjo': [
        ('Base (Pondok Mutiara Sidoarjo)', 0.75),
        ('Apotek K24 Pondok Jati Sidoarjo', 1.9),
        ('Apotek Kimia Farma 180 Pahlawan', 2.2),
        ('Apotek Kimia Farma Diponegoro', 3.8),
        ('Forza Apotik', 2.6),
        ('Apotek Morinda', 4.2),
        ('Apotik Tujuh', 3.4),
        ('Apotik Sri Mentari', 4.4),
        ('Apotek Gama', 3.5),
        ('Viva Apotek Bluru Kidul', 4.4),
        ('Apotek Nurmi', 6.5),
        ('Apotek Tawang', 2.9)
    ],
    'Apotek K24 Pondok Jati Sidoarjo': [
        ('Base (Pondok Mutiara Sidoarjo)', 2.1),
        ('Apotek K24 Jati Sidoarjo', 1.9),
        ('Apotek Kimia Farma 180 Pahlawan', 1.4),
        ('Apotek Kimia Farma Diponegoro', 3.0),
        ('Forza Apotik', 1.9),
        ('Apotek Morinda', 3.5),
        ('Apotik Tujuh', 2.7),
        ('Apotik Sri Mentari', 3.6),
        ('Apotek Gama', 2.8),
        ('Viva Apotek Bluru Kidul', 3.6),
        ('Apotek Nurmi', 5.8),
        ('Apotek Tawang', 2.2)
    ],
    'Apotek Kimia Farma 180 Pahlawan': [
        ('Base (Pondok Mutiara Sidoarjo)', 2.3),
        ('Apotek K24 Jati Sidoarjo', 2.2),
        ('Apotek K24 Pondok Jati Sidoarjo', 1.4),
        ('Apotek Kimia Farma Diponegoro', 2.8),
        ('Forza Apotik', 1.2),
        ('Apotek Morinda', 2.8),
        ('Apotik Tujuh', 2.0),
        ('Apotik Sri Mentari', 3.0),
        ('Apotek Gama', 2.1),
        ('Viva Apotek Bluru Kidul', 3.0),
        ('Apotek Nurmi', 5.1),
        ('Apotek Tawang', 1.9)
    ],
    'Apotek Kimia Farma Diponegoro': [
        ('Base (Pondok Mutiara Sidoarjo)', 3.9),
        ('Apotek K24 Jati Sidoarjo', 3.8),
        ('Apotek K24 Pondok Jati Sidoarjo', 3.0),
        ('Apotek Kimia Farma 180 Pahlawan', 2.8),
        ('Forza Apotik', 0.9),
        ('Apotek Morinda', 2.5),
        ('Apotik Tujuh', 1.7),
        ('Apotik Sri Mentari', 1.5),
        ('Apotek Gama', 0.6),
        ('Viva Apotek Bluru Kidul', 2.6),
        ('Apotek Nurmi', 4.8),
        ('Apotek Tawang', 3.6)
    ],
    'Forza Apotik': [
        ('Base (Pondok Mutiara Sidoarjo)', 2.7),
        ('Apotek K24 Jati Sidoarjo', 2.6),
        ('Apotek K24 Pondok Jati Sidoarjo', 1.9),
        ('Apotek Kimia Farma 180 Pahlawan', 1.2),
        ('Apotek Kimia Farma Diponegoro', 0.9),
        ('Apotek Morinda', 1.6),
        ('Apotik Tujuh', 0.8),
        ('Apotik Sri Mentari', 1.8),
        ('Apotek Gama', 0.9),
        ('Viva Apotek Bluru Kidul', 1.7),
        ('Apotek Nurmi', 3.9),
        ('Apotek Tawang', 2.7)
    ],
    'Apotek Morinda': [
        ('Base (Pondok Mutiara Sidoarjo)', 4.3),
        ('Apotek K24 Jati Sidoarjo', 4.2),
        ('Apotek K24 Pondok Jati Sidoarjo', 3.5),
        ('Apotek Kimia Farma 180 Pahlawan', 2.8),
        ('Apotek Kimia Farma Diponegoro', 2.5),
        ('Forza Apotik', 1.6),
        ('Apotik Tujuh', 2.3),
        ('Apotik Sri Mentari', 4.1),
        ('Apotek Gama', 3.3),
        ('Viva Apotek Bluru Kidul', 0.5),
        ('Apotek Nurmi', 1.7),
        ('Apotek Tawang', 2.6)
    ],
    'Apotik Tujuh': [
        ('Base (Pondok Mutiara Sidoarjo)', 3.5),
        ('Apotek K24 Jati Sidoarjo', 3.4),
        ('Apotek K24 Pondok Jati Sidoarjo', 2.7),
        ('Apotek Kimia Farma 180 Pahlawan', 2.0),
        ('Apotek Kimia Farma Diponegoro', 1.7),
        ('Forza Apotik', 0.8),
        ('Apotek Morinda', 2.3),
        ('Apotik Sri Mentari', 3.3),
        ('Apotek Gama', 1.6),
        ('Viva Apotek Bluru Kidul', 1.7),
        ('Apotek Nurmi', 4.0),
        ('Apotek Tawang', 3.1)
    ],
    'Apotik Sri Mentari': [
        ('Base (Pondok Mutiara Sidoarjo)', 4.5),
        ('Apotek K24 Jati Sidoarjo', 4.4),
        ('Apotek K24 Pondok Jati Sidoarjo', 3.6),
        ('Apotek Kimia Farma 180 Pahlawan', 3.0),
        ('Apotek Kimia Farma Diponegoro', 1.5),
        ('Forza Apotik', 1.8),
        ('Apotek Morinda', 4.1),
        ('Apotik Tujuh', 3.3),
        ('Apotek Gama', 0.85),
        ('Viva Apotek Bluru Kidul', 2.8),
        ('Apotek Nurmi', 5.3),
        ('Apotek Tawang', 4.1)
    ],
    'Apotek Gama': [
        ('Base (Pondok Mutiara Sidoarjo)', 3.6),
        ('Apotek K24 Jati Sidoarjo', 3.5),
        ('Apotek K24 Pondok Jati Sidoarjo', 2.8),
        ('Apotek Kimia Farma 180 Pahlawan', 2.1),
        ('Apotek Kimia Farma Diponegoro', 0.6),
        ('Forza Apotik', 0.9),
        ('Apotek Morinda', 3.3),
        ('Apotik Tujuh', 1.6),
        ('Apotik Sri Mentari', 0.85),
        ('Viva Apotek Bluru Kidul', 1.9),
        ('Apotek Nurmi', 4.5),
        ('Apotek Tawang', 3.2)
    ],
    'Viva Apotek Bluru Kidul': [
        ('Base (Pondok Mutiara Sidoarjo)', 4.5),
        ('Apotek K24 Jati Sidoarjo', 4.4),
        ('Apotek K24 Pondok Jati Sidoarjo', 3.6),
        ('Apotek Kimia Farma 180 Pahlawan', 3.0),
        ('Apotek Kimia Farma Diponegoro', 2.6),
        ('Forza Apotik', 1.7),
        ('Apotek Morinda', 0.5),
        ('Apotik Tujuh', 1.7),
        ('Apotik Sri Mentari', 2.8),
        ('Apotek Gama', 1.9),
        ('Apotek Nurmi', 2.2),
        ('Apotek Tawang', 2.7)
    ],
    'Apotek Nurmi': [
        ('Base (Pondok Mutiara Sidoarjo)', 6.6),
        ('Apotek K24 Jati Sidoarjo', 6.5),
        ('Apotek K24 Pondok Jati Sidoarjo', 5.8),
        ('Apotek Kimia Farma 180 Pahlawan', 5.1),
        ('Apotek Kimia Farma Diponegoro', 4.8),
        ('Forza Apotik', 3.9),
        ('Apotek Morinda', 1.7),
        ('Apotik Tujuh', 4.0),
        ('Apotik Sri Mentari', 5.3),
        ('Apotek Gama', 4.5),
        ('Viva Apotek Bluru Kidul', 2.2),
        ('Apotek Tawang', 4.3)
    ],
    'Apotek Tawang': [
        ('Base (Pondok Mutiara Sidoarjo)', 3.0),
        ('Apotek K24 Jati Sidoarjo', 2.9),
        ('Apotek K24 Pondok Jati Sidoarjo', 2.2),
        ('Apotek Kimia Farma 180 Pahlawan', 1.9),
        ('Apotek Kimia Farma Diponegoro', 3.6),
        ('Forza Apotik', 2.7),
        ('Apotek Morinda', 2.6),
        ('Apotik Tujuh', 3.1),
        ('Apotik Sri Mentari', 4.1),
        ('Apotek Gama', 3.2),
        ('Viva Apotek Bluru Kidul', 2.7),
        ('Apotek Nurmi', 4.3)
    ]
}

def calculate_route_length(route, graph):
    length = 0
    for i in range(len(route) - 1):
        length += graph[route[i]][route[i+1]]['weight']
    length += graph[route[-1]][route[0]]['weight']
    return length

def simulated_annealing(graph, initial_temperature, cooling_rate, stopping_temperature):
    nodes = restock_nodes
    current_route = nodes.copy()
    current_length = calculate_route_length(current_route, graph)
    temperature = initial_temperature

    best_route = current_route.copy()
    best_length = current_length

    while temperature > stopping_temperature:
        new_route = current_route.copy()
        i, j = random.sample(range(1, len(nodes)), 2)
        new_route[i], new_route[j] = new_route[j], new_route[i]

        new_length = calculate_route_length(new_route, graph)
        x = new_length - current_length

        if x < 0 or math.exp(-x / temperature) > random.random():
            current_route = new_route
            current_length = new_length

            if new_length < best_length:
                best_route = new_route
                best_length = new_length

        temperature *= cooling_rate
    
    return best_route, best_length

def dijkstra(graph, start, goal):
    distances = {node: float('inf') for node in graph}
    previous_nodes = {node: None for node in graph}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_distance, current_node = heapq.heappop(pq)
        
        if goal and current_node == goal:
            path = []
            while current_node is not None:
                path.append(current_node)
                current_node = previous_nodes[current_node]
            path = path[::-1] 
            return path, (distances[goal]*2)

        if current_distance > distances[current_node]:
            continue
        
        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

G = nx.Graph()
for node in graph:
    for neighbor, weight in graph[node]:
        G.add_edge(node, neighbor, weight=weight)

pos = nx.kamada_kawai_layout(G)

print("Daftar Apotek:")
for i, node in enumerate(nodes, 1):
    print(f"{i}. {node}")

def get_restock_nodes(nodes):
    while True:
        try:
            restock_input = input("Masukkan nomor apotek yang memerlukan restock (pisahkan dengan koma jika lebih dari satu, atau ketik 'semuanya' untuk memilih semua): ")
            if restock_input.lower() == "semuanya":
                return nodes.copy()
            else:
                restock_indices = list(map(int, restock_input.split(',')))
                if len(restock_indices) != 1:
                    restock_indices.insert(0, 1)
                if len(restock_indices) != len(set(restock_indices)):
                    raise ValueError("Terdapat duplikasi dalam input.")
                if any(i < 1 or i > len(nodes) for i in restock_indices):
                    raise ValueError("Indeks apotek harus berada dalam rentang yang valid.")
                return [nodes[i-1] for i in restock_indices]
        except ValueError as e:
            print(f"Input tidak valid: {e}. Silakan coba lagi.")
            
restock_nodes = get_restock_nodes(nodes)
start_node = 'Base (Pondok Mutiara Sidoarjo)'

if len(restock_nodes) == 1:
    restock_node = restock_nodes[0]
    best_route, best_length = dijkstra(graph, start_node, restock_node)
else:
    initial_temperature = 5000000
    cooling_rate = 0.995
    stopping_temperature = 1e-8

    best_route, best_length = simulated_annealing(G, initial_temperature, cooling_rate, stopping_temperature)

print("Rute terbaik:", best_route)
print("Panjang rute:", best_length)

plt.figure(figsize=(12, 8))

nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=500, font_size=10, font_weight='bold')
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=8)

if len(restock_nodes) == 1:
    best_route_edges = [(best_route[i], best_route[i+1]) for i in range(len(best_route)-1)]
else:
    best_route_edges = [(best_route[i], best_route[i+1]) for i in range(len(best_route)-1)]
    best_route_edges.append((best_route[-1], best_route[0]))
nx.draw_networkx_edges(G, pos, edgelist=best_route_edges, edge_color='r', width=2)

plt.title('Medical Supply Chain')
plt.show()