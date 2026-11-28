# Data Structures & Algorithms Roadmap & Repository

[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](https://github.com/CODEMASTER-ABDULLAH-92/fucking-dsa/pulls)
[![Open Source Love](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-red.svg?style=flat-square)](https://github.com/CODEMASTER-ABDULLAH-92/fucking-dsa)

Welcome to this open-source **Data Structures & Algorithms** repository! This project serves as a structured, multi-language reference guide following a dedicated learning and implementation roadmap. 

**This repository is open for contributions!** Whether you want to optimize existing code or add implementations in new languages, your contributions are warmly welcome.

---

## 🗺️ Repository Roadmap

We actively follow this structured roadmap as we build out the repository. Contributors are encouraged to pick any topic or pattern below and add their solutions to the corresponding directory.

### Part 1: Core Data Structures
- [ ] **List / Array** *(Base Python implementation available)*
- [ ] **String** *(Base Python implementation available)*
- [ ] **Linked List** (Singly, Doubly, Circular)
- [ ] **Stack**
- [ ] **Queue** (Simple, Circular, Deque)
- [ ] **Hash Map**
- [ ] **Hash Set**
- [ ] **Binary Tree**
- [ ] **Binary Search Tree (BST)**
- [ ] **Heap / Priority Queue** (Min-Heap, Max-Heap)
- [ ] **Graph** (Adjacency List/Matrix, BFS, DFS)
- [ ] **Trie / Prefix Tree**

### Part 2: Essential Algorithmic Patterns
- [ ] **Two Pointers**
- [ ] **Sliding Window**
- [ ] **Prefix Sum**
- [ ] **Difference Array**
- [ ] **Kadane's Algorithm**
- [ ] **In-place Array Manipulation**
- [ ] **Sorting** (Merge Sort, Quick Sort, Cyclic Sort, etc.)
- [ ] **Binary Search**
- [ ] **Fast & Slow Pointers** (Floyd's Cycle Detection)
- [ ] **Bit Manipulation**

---

## Repository Structure

The repository is organized by **Data Structure** and **Algorithmic Pattern**. Currently, the base implementations are written in **Python**, and we are expanding to include **C++**, **Java**, **Kotlin**, and other languages.

```text
fucking-dsa/
├── Data_Structures/ (or root topic folders)
│   ├── List/
│   │   ├── list_implementation.py      # Existing Python implementation
│   │   ├── array_implementation.cpp    # Example: Add C++ implementation here
│   │   └── ListImplementation.java     # Example: Add Java implementation here
│   │
│   ├── String/
│   │   ├── string_implementation.py    # Existing Python implementation
│   │   ├── string_implementation.cpp   # Example: Add C++ implementation here
│   │   └── StringImplementation.kt     # Example: Add Kotlin implementation here
│   │
│   ├── Linked_List/
│   ├── Stack/
│   └── ... (Other roadmap topics)
│
├── Patterns/ (or topic-level folders)
│   ├── Two_Pointers/
│   ├── Sliding_Window/
│   └── ... (Other algorithmic patterns)
│
└── README.md
```

---

## 🤝 How to Contribute

Follow these steps to clone the repository and add your solutions:

### 1. Fork & Clone the Repository
1. Click the **Fork** button at the top right of the [repository page](https://github.com/CODEMASTER-ABDULLAH-92/fucking-dsa) to create your own copy.
2. Clone your forked repository to your local machine (or clone directly to explore):
   ```bash
   git clone https://github.com/CODEMASTER-ABDULLAH-92/fucking-dsa.git

   ```
   *(Tip: If you forked the repo, replace `CODEMASTER-ABDULLAH-92` with your own GitHub username in the URL above).*

### 2. Add Your Code (Follow Folder Guidelines)
When adding a new implementation, always place your file inside the **existing topic folder** rather than creating separate folders for different programming languages.

* **Adding to an existing topic (e.g., `List/` or `String/`):**
  Navigate to the folder (such as `List/`). Since the Python implementation is already there, simply create a new file for your language (e.g., `list.cpp`, `Array.java`, or `List.kt`) inside that exact same folder.
* **Adding a new topic from the Roadmap:**
  If a folder for a roadmap topic does not exist yet (e.g., `Linked_List/` or `Sliding_Window/`), create a new folder matching the roadmap name and place your implementation inside it.

### 3. Contribution Standards
To keep the codebase clean, educational, and easy to navigate, please follow these standards:
* **Clear File Naming:** Use descriptive names with the proper file extension (e.g., `kadanes_algorithm.cpp`, `TwoPointers.java`, `sliding_window.kt`).
* **Clean & Tested Code:** Ensure your code compiles/runs without errors and handles edge cases properly.
* **Documentation & Complexity:** Include brief comments explaining your approach along with the **Time Complexity** ($O(n)$) and **Space Complexity** ($O(1)$).
* **Respect Existing Work:** Do not modify or delete existing working files in other languages unless you are fixing a verified bug.

### 4. Commit & Push Your Changes
Create a dedicated branch for your feature or language addition, then commit and push:
```bash
git checkout -b add-cpp-string-implementation
git add .
git commit -m "Add C++ implementation for Strings"
git push origin add-cpp-string-implementation
```

### 5. Submit a Pull Request
1. Navigate to the original repository: [CODEMASTER-ABDULLAH-92/fucking-dsa](https://github.com/CODEMASTER-ABDULLAH-92/fucking-dsa).
2. Click on **Pull Requests** > **New Pull Request**.
3. Select your branch and submit your Pull Request with a clear summary of what you added!

---

## 🌐 Supported & Wanted Languages

- [ ] **Python** (Base Implementations)
- [ ] **C++**
- [ ] **Java**
- [ ] **Kotlin**
- [ ] **JavaScript / TypeScript**
- [ ] **Go / Rust / C#** *(All languages are welcome!)*

---

**Happy Coding! Feel free to star ⭐ the repository if you find it helpful.**
