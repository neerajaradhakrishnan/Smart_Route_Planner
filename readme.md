# 🚦 Smart Route Planner

## 🌍 Overview
This project simulates a simple route planning system, similar to how navigation apps suggest the best path between two locations.

Using graph theory, each location is treated as a node and each connection between them has a cost (distance, time, or effort). The system then calculates the most efficient route between a source and destination.

---

## 💡 Problem Idea
In real-world navigation, finding the shortest or cheapest path is important for saving time and resources. This project demonstrates how such problems can be solved using algorithms.

---

## ⚙️ How It Works
- The graph is stored using an adjacency list
- Each edge has a weight representing cost
- Dijkstra’s Algorithm is used to compute shortest paths
- The program reconstructs the actual route taken
- It also explains the cost step-by-step

---

## ✨ Key Features
✔ Interactive menu-driven program  
✔ Displays full graph structure  
✔ Finds shortest path between two nodes  
✔ Shows complete route (not just distance)  
✔ Step-by-step cost explanation  

---

## 🧠 Algorithm Used
**Dijkstra’s Algorithm**

It works by:
1. Starting from a source node
2. Exploring the nearest node first
3. Updating distances dynamically
4. Ensuring the shortest path is found efficiently

---

## ▶️ How to Run

1. Make sure Python is installed  
2. Run the program: python main.py
3. Choose from the menu:
- View graph
- Find shortest path
- Exit

---

## 📊 Example

Input:
Start Node: A  
End Node: E  

Output:
Shortest Path: A → C → D → E  
Total Cost: 10  

Cost Breakdown:
A → C (1)  
C → D (2)  
D → E (7)  

---

## 📚 Concepts Demonstrated
- Graph Representation (Adjacency List)
- Greedy Algorithms
- Priority Queue (Heap)
- Path Reconstruction

---

## 🚀 Possible Improvements
- Accept dynamic graph input from user
- Add graphical visualization
- Convert into a web-based application

---

## 👩‍💻 Author
Neeraja Radhakrishnan

---

## 📌 Note
This project was developed as part of a Data Structures and Graph Theory study to understand real-world applications of shortest path algorithms.