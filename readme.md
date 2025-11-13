# In-Memory Cache with Pluggable Eviction Policy  
---

## ✅ Task 1: In-Memory Cache (LRU + FIFO)

### ✔ Requirements Achieved
- O(1) `get` and `put`
- Pluggable eviction policies using Strategy Pattern
- Implemented policies:
  - **LRU (Least Recently Used)**
  - **FIFO (First In First Out)**
- Uses:
  - HashMap (`dict`) → O(1) lookup & update
  - Doubly linked list → O(1) movement and eviction
- Code written in pure Python (no external libraries)

---

## 📌 Design Overview

### 🔹 Strategy Pattern (Pluggable Policy)
The cache uses the **Strategy Pattern**:  
`EvictionPolicy` is the abstract interface and  
`LRUEvictionPolicy` / `FIFOEvictionPolicy` are concrete strategies.

This allows swapping eviction logic without modifying the cache.

Example:
```python
cache = Cache(3, LRUEvictionPolicy())
cache2 = Cache(3, FIFOEvictionPolicy())
