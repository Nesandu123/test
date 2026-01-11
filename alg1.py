from collections import deque

# ===============================
# DATA
# ===============================
students = [
    {"id": 101, "name": "Sandali", "marks": 78},
    {"id": 102, "name": "Nimal", "marks": 85},
    {"id": 103, "name": "Kamal", "marks": 65},
    {"id": 104, "name": "Ayesha", "marks": 92},
]

friend_graph = {
    "Sandali": ["Nimal", "Ayesha"],
    "Nimal": ["Sandali", "Kamal"],
    "Ayesha": ["Sandali"],
    "Kamal": ["Nimal"]
}

activities = [
    (1, 4),
    (3, 5),
    (0, 6),
    (5, 7),
    (8, 9),
    (5, 9)
]

# ===============================
# MERGE SORT (SORT BY MARKS)
# ===============================
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i]["marks"] < right[j]["marks"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

# ===============================
# BINARY SEARCH (SEARCH BY ID)
# ===============================
def binary_search(arr, target_id):
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid]["id"] == target_id:
            return arr[mid]
        elif arr[mid]["id"] < target_id:
            low = mid + 1
        else:
            high = mid - 1

    return None

# ===============================
# BFS (GRAPH TRAVERSAL)
# ===============================
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    traversal = []

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            traversal.append(node)
            queue.extend(graph[node])

    return traversal

# ===============================
# GREEDY ALGORITHM (ACTIVITY SELECTION)
# ===============================
def activity_selection(activities):
    activities.sort(key=lambda x: x[1])
    selected = [activities[0]]

    for i in range(1, len(activities)):
        if activities[i][0] >= selected[-1][1]:
            selected.append(activities[i])

    return selected

# ===============================
# MAIN PROGRAM
# ===============================
print("=== Student Management System ===\n")

# Sorting
sorted_students = merge_sort(students)
print("Students sorted by marks:")
for s in sorted_students:
    print(s)

# Searching
students_sorted_by_id = sorted(students, key=lambda x: x["id"])
result = binary_search(students_sorted_by_id, 103)
print("\nSearch result for ID 103:")
print(result if result else "Student not found")

# BFS Traversal
print("\nFriend Network BFS Traversal:")
print(bfs(friend_graph, "Sandali"))

# Activity Selection
print("\nSelected activities (Greedy Algorithm):")
print(activity_selection(activities))
