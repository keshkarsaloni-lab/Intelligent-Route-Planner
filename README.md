## 🚀 Intelligent Route Planner Using Graph Algorithms

---

A Data Structures and Algorithms (DSA) project that simulates an intelligent route planning system using Graph Theory, BFS, DFS, and Dijkstra's Shortest Path Algorithm.

The project models a city road network as a weighted graph and computes the most efficient route between two locations. It demonstrates how modern navigation, logistics, and transportation systems optimize routes using graph algorithms.

---

## 📌 Project Overview

Route optimization is a fundamental problem in navigation systems, ride-sharing applications, logistics platforms, and transportation networks.

This project represents locations as graph nodes and roads as weighted edges. Using Dijkstra's Algorithm and a Priority Queue (Min Heap), the system calculates the shortest route between a source and destination.

The project also includes graph traversal algorithms (BFS and DFS), route reconstruction, analytics reporting, and graph visualization.

---

## 🎯 Problem Statement

Given a network of connected locations and road distances, determine the most efficient route between two points while minimizing total travel distance.

The system should:

- Model a city as a weighted graph
- Store road connections efficiently
- Find the shortest path
- Reconstruct the optimal route
- Display route analytics
- Visualize the road network

---

## 🌍 Real-World Applications

- Google Maps
- Uber
- Ola
- Swiggy
- Zomato
- Amazon Logistics
- Fleet Management Systems
- Delivery Route Optimization
- Emergency Response Routing
- Transportation Networks

---

## 🧠 DSA Concepts Implemented

Concept| Usage
Graph Data Structure| Road Network Representation
Weighted Graph| Distance-Based Routing
Adjacency List| Efficient Graph Storage
BFS| Graph Traversal
DFS| Deep Graph Exploration
Dijkstra Algorithm| Shortest Path Calculation
Priority Queue (Min Heap)| Route Optimization
Path Reconstruction| Route Generation
Graph Visualization| Network Representation

---

## ⚙️ Technologies Used

- Python
- Graph Theory
- NetworkX
- Matplotlib
- Heapq (Priority Queue)
- Object-Oriented Programming

---

## 🏗️ Project Architecture

User Input
     │
     ▼
Source & Destination
     │
     ▼
Graph Construction
     │
     ▼
Adjacency List Representation
     │
     ▼
BFS / DFS Traversal
     │
     ▼
Dijkstra Algorithm
     │
     ▼
Shortest Path Reconstruction
     │
     ▼
Route Analytics Dashboard
     │
     ▼
Graph Visualization

---

```

## 📂 Project Structure

Intelligent-Route-Planner/
│
├── data/
│   └── sample_data.py
│
├── src/
│   ├── bfs.py
│   ├── dfs.py
│   ├── dijkstra.py
│   ├── graph.py
│   ├── dashboard.py
│   └── visualization.py
│
├── outputs/
│   └── route_graph.png
│
├── .gitignore
├── requirements.txt
├── README.md
└── main.py

```

---

## ✨ Features

- Graph-based city modeling
- Weighted road network
- BFS traversal
- DFS traversal
- Dijkstra shortest path algorithm
- Priority queue optimization
- Route reconstruction
- Route analytics dashboard
- CLI-based interaction
- Graph visualization
- Modular project architecture

---

## 🚀 Installation

Clone Repository

git clone https://github.com/keshkarsaloni-lab/Intelligent-Route-Planner.git
cd Intelligent-Route-Planner

Create Virtual Environment

Windows

python -m venv venv
venv\Scripts\activate

Linux / Mac

python3 -m venv venv
source venv/bin/activate

Install Dependencies

pip install -r requirements.txt

---

## ▶️ Running the Project

python main.py

---

## 📥 Sample Input

Enter Source Location: A
Enter Destination Location: F

---

## 📤 Sample Output

Source Location      : A
Destination Location : F

Optimized Route:

A -> B -> D -> E -> F

Total Stops          : 5
Total Distance       : 14 km

Algorithm Used       : Dijkstra Algorithm

---

## 📊 Graph Visualization

The project automatically generates a visual graph representation of the city network.

Generated file:

outputs/route_graph.png

The visualization includes:

- Nodes (Locations)
- Edges (Roads)
- Distance Labels
- Complete Network Layout

---

# 📸 Project Screenshots

## 1. Adjacency List Representation

![Adjacency List Representation](docs/screenshots/01_adjacency_list_representation.png)

---

## 2. Graph Validation Report

![Graph Validation Report](docs/screenshots/02_graph_validation_report.png)

---

## 3. Graph Statistics

![Graph Statistics](docs/screenshots/03_graph_statistics.png)

---

## 4. BFS and DFS Traversal

![BFS and DFS Traversal](docs/screenshots/04_bfs_dfs_traversal.png)

---

## 5. CLI User Input

![CLI User Input](docs/screenshots/05_cli_input.png)

---

## 6. Shortest Path Report

![Shortest Path Report](docs/screenshots/06_shortest_path_report.png)

---

## 7. Analytics Dashboard

![Analytics Dashboard](docs/screenshots/07_analytics_dashboard.png)

---

## 8. Graph Visualization

![Graph Visualization](outputs/route_graph.png)

---

# 🎥 Project Demo Video

[▶️ Watch Intelligent Route Planner Demo](docs/Intelligent_Route_Planner.mp4)

---

## ⏱️ Time Complexity Analysis

Algorithm| Complexity
BFS| O(V + E)
DFS| O(V + E)
Dijkstra (Min Heap)| O((V + E) log V)

---

## 🎓 Learning Outcomes

This project helped in understanding:

- Graph Theory Fundamentals
- Weighted Graph Modeling
- Adjacency List Representation
- Graph Traversal Algorithms
- BFS & DFS
- Dijkstra's Shortest Path Algorithm
- Priority Queues and Heaps
- Route Optimization Techniques
- Graph Visualization
- Modular Software Development
- GitHub Project Management

---

## 🔮 Future Enhancements

- Real Map Integration
- GPS-Based Routing
- Traffic-Aware Route Optimization
- A* Search Algorithm
- Multiple Route Suggestions
- Dynamic Edge Weights
- Real-Time Navigation Features

---

## 🏆 Project Highlights

✔ Industry-Relevant DSA Project

✔ Practical Use of Graph Algorithms

✔ Route Optimization Simulation

✔ Visualization Support

✔ GitHub Portfolio Ready

✔ Interview Discussion Ready

---

## Author

Saloni Keshkar

---