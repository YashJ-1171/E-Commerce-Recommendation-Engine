# 🛒 E-Commerce Product Recommendation Engine

An industry-oriented algorithmic backend project demonstrating the application of Data Structures (HashMaps, Heaps/Priority Queues) to solve real-world e-commerce recommendation problems.

## 🚀 Problem Statement
Modern e-commerce platforms process millions of items. Generating personalized recommendations in real-time requires highly optimized data retrieval and ranking mechanisms to prevent slow page loads and poor user experience.

## 🧠 Core DSA Concepts Utilized
* **HashMaps (Dictionaries):** $O(1)$ time complexity for mapping Users and Products, allowing instant access to interactions.
* **Sets:** $O(1)$ lookup times for filtering out products a user has already purchased.
* **Priority Queue (Min-Heap):** $O(P \log K)$ time complexity used to efficiently rank and retrieve the Top K recommended items without needing to sort the entire product database ($O(P \log P)$).

## 📁 Folder Structure
* `/src` - Contains Core Engine Logic and Object Models
* `/outputs` - Generated text reports
* `main.py` - CLI Entry point

## ⚙️ How to Run
1. Clone the repository.
2. Ensure you have Python 3.8+ installed.
3. Run `python main.py` in your terminal.

## 📈 Learning Outcomes
Demonstrates how abstract data structures are directly applied to backend architecture, search algorithms, and user-behavior modeling.