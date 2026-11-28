# Data Structures & Algorithms Repository

Welcome to this open-source repository! This project serves as a central collection of Data Structures and Algorithms implementations across multiple programming languages. 

**This repository is open for contributions!** Whether you want to improve existing code or add implementations in new languages, your contributions are welcome.

---

## 📂 Repository Structure

The repository is organized by data structure/topic. Currently, the base implementations are in **Python**, and we are actively expanding to include **C++**, **Java**, **Kotlin**, and other languages.

```text
├── List/
│   ├── list_implementation.py      # Existing Python implementation
│   ├── array_implementation.cpp    # Example: Add C++ implementation here
│   └── ListImplementation.java     # Example: Add Java implementation here
│
├── String/
│   ├── string_implementation.py    # Existing Python implementation
│   ├── string_implementation.cpp   # Example: Add C++ implementation here
│   └── StringImplementation.kt     # Example: Add Kotlin implementation here
│
└── README.md
```

---

## 🤝 How to Contribute

Follow these simple steps to clone the repository and add your code:

### 1. Fork & Clone the Repository
1. Click the **Fork** button at the top right of this repository to create your own copy.
2. Clone your forked repository to your local machine:
   ```bash
   https://github.com/CODEMASTER-ABDULLAH-92/fucking-dsa.git .
   ```

### 2. Add Your Code (Follow Folder Guidelines)
When adding a new implementation, please place your file inside the **existing topic folder** rather than creating duplicate folders for different languages.

* **Adding to an existing topic (e.g., Lists / Arrays):**
  Navigate to the `List/` folder. Since the Python implementation is already there, simply create a new file for your language (e.g., `list.cpp`, `Array.java`, or `List.kt`) inside that same `List/` folder.
* **Adding to Strings:**
  Navigate to the `String/` folder and add your C++, Java, Kotlin, or other language implementation right alongside the Python file.
* **Adding a new topic:**
  If a folder for your data structure does not exist yet (e.g., `Trees/` or `Graphs/`), feel free to create a new folder with a clear, capitalized name and place your file inside it.

### 3. Contribution Guidelines
To keep the repository clean and easy to navigate, please follow these rules:
* **File Naming:** Use clear, descriptive names with the appropriate file extension (e.g., `binary_search.cpp`, `StringReversal.java`).
* **Code Quality:** Ensure your code is well-formatted, readable, and free of syntax errors.
* **Comments:** Include brief comments explaining the logic, time complexity, and space complexity of your implementation.
* **Keep it organized:** Do not modify or delete existing working files in other languages unless you are fixing a confirmed bug.

### 4. Commit & Push Your Changes
Once you have added your file, stage, commit, and push your changes to your forked repository:

```bash
git checkout -b add-cpp-string-implementation
git add .
git commit -m "Add C++ implementation for Strings"
git push origin add-cpp-string-implementation
```

### 5. Open a Pull Request
1. Go to the original repository on GitHub.
2. Click on **Pull Requests** > **New Pull Request**.
3. Select your branch and submit your Pull Request with a brief description of what you added!

---

## 🌟 Supported & Wanted Languages
* [x] Python (Base Implementations)
* [ ] C++
* [ ] Java
* [ ] Kotlin
* [ ] JavaScript / TypeScript
* [ ] Go / Rust / C# (All languages welcome!)

Thank you for helping grow this resource!
