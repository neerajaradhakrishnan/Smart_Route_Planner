import heapq

class Graph:
    def __init__(self):
        self.graph = {}
		
    def add_edge(self, u, v, w):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append((v, w))
        self.graph[v].append((u, w))  # undirected
	
	
    def display(self):
        print("\nGraph Representation:")
        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")
			

	#Dijkstra Algorithm - To compute shortest distance
    def dijkstra(self, start, end):
        distances = {node: float('inf') for node in self.graph}
        previous = {node: None for node in self.graph}

        distances[start] = 0
        pq = [(0, start)]

        while pq:
            current_distance, current_node = heapq.heappop(pq)

            for neighbor, weight in self.graph[current_node]:
                distance = current_distance + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current_node
                    heapq.heappush(pq, (distance, neighbor))
            #Path Reconstruction
            path = []
            current = end

        while current:
            path.append(current)
            current = previous[current]

        path.reverse()

        return distances[end], path
		
		

g = Graph()
edges = [
    ('A', 'B', 3),
    ('A', 'C', 1),
    ('B', 'C', 7),
    ('B', 'D', 5),
    ('C', 'D', 2),
    ('D', 'E', 7)
]

for u, v, w in edges:
    g.add_edge(u, v, w)
	
while True:
    print("\n===== SMART ROUTE PLANNER =====")
    print("1. Show Graph")
    print("2. Find Shortest Path")
    print("3. Exit")

    choice = input("Enter your choice: ")
	
	
    if choice == '1':
        g.display()
		
    elif choice == '2':
        start = input("Enter start node: ")
        end = input("Enter destination node: ")

        distance, path = g.dijkstra(start, end)

        print("\n📍 Shortest Path:", " → ".join(path))
        print("💰 Total Cost:", distance)
		
        print("\n🔍 Step-by-step cost breakdown:")
        for i in range(len(path) - 1):
            u = path[i]
            v = path[i + 1]

            for neighbor, weight in g.graph[u]:
                if neighbor == v:
                    print(f"{u} → {v} (cost {weight})")
					
    elif choice == '3':
        print("Exiting program...")
        break
		
    else:
        print("Invalid choice! Try again.")