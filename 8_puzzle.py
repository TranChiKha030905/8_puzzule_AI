import collections
import time

# Biểu diễn trạng thái ban đầu A và đích B
# Số 0 đại diện cho ô trống
START_STATE = (
    (7, 2, 4),
    (5, 0, 6),
    (8, 3, 1)
)

GOAL_STATE = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8)
)

def find_blank(state):
    """Tìm vị trí ô trống (số 0)"""
    for r in range(3):
        for c in range(3):
            if state[r][c] == 0:
                return r, c

def get_neighbors(state):
    """Sinh ra các trạng thái tiếp theo từ trạng thái hiện tại"""
    neighbors = []
    r, c = find_blank(state)
    
    # Các hướng đi: Lên, Xuống, Trái, Phải
    directions = [(-1, 0, 'Lên'), (1, 0, 'Xuống'), (0, -1, 'Trái'), (0, 1, 'Phải')]
    
    for dr, dc, move in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            # Tạo bản sao của trạng thái và hoán đổi vị trí
            new_state = [list(row) for row in state]
            new_state[r][c], new_state[nr][nc] = new_state[nr][nc], new_state[r][c]
            neighbors.append((tuple(tuple(row) for row in new_state), move))
            
    return neighbors

def print_solution(path):
    """In ra đường đi từ đầu đến cuối"""
    if path is None:
        print("Không tìm thấy đường đi!")
        return

    print(f"--> Tìm thấy lời giải sau {len(path)} bước:")
    for i, step in enumerate(path):
        print(f"Bước {i+1}: Di chuyển ô trống sang {step}")
    print("-" * 30)

# --- Thuật toán BFS ---
def solve_bfs(start, goal):
    print("\nĐang chạy BFS (Tìm kiếm theo chiều rộng)...")
    queue = collections.deque([(start, [])]) # Hàng đợi chứa (trạng thái, đường_đi)
    visited = set([start])
    
    start_time = time.time()
    nodes_explored = 0

    while queue:
        current_state, path = queue.popleft()
        nodes_explored += 1
        
        if current_state == goal:
            print(f"Thời gian chạy: {time.time() - start_time:.4f}s")
            print(f"Số trạng thái đã duyệt: {nodes_explored}")
            return path
        
        for next_state, move in get_neighbors(current_state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [move]))
    return None

# --- Thuật toán DFS ---
def solve_dfs(start, goal, limit=30):
    """
    DFS giới hạn độ sâu (để tránh tràn bộ nhớ hoặc lặp vô tận).
    Bài toán 8-puzzle thực tế giải bằng DFS thuần rất kém hiệu quả.
    """
    print(f"\nĐang chạy DFS (Giới hạn độ sâu = {limit})...")
    stack = [(start, [])]
    visited = set() # Lưu (trạng thái, độ sâu) để cho phép đi lại trạng thái cũ nếu đường mới ngắn hơn (tuỳ biến thể)
    # Ở đây dùng visited đơn giản để tránh lặp vòng tròn
    visited_states = set([start]) 

    start_time = time.time()
    nodes_explored = 0

    while stack:
        current_state, path = stack.pop()
        nodes_explored += 1

        if current_state == goal:
            print(f"Thời gian chạy: {time.time() - start_time:.4f}s")
            print(f"Số trạng thái đã duyệt: {nodes_explored}")
            return path
        
        if len(path) < limit:
            # Lấy các trạng thái con
            # Đảo ngược thứ tự để ưu tiên hướng đi nào đó nếu muốn (không bắt buộc)
            for next_state, move in reversed(get_neighbors(current_state)):
                if next_state not in visited_states:
                    visited_states.add(next_state)
                    stack.append((next_state, path + [move]))
    
    print("Không tìm thấy đích trong giới hạn độ sâu này.")
    return None

if __name__ == "__main__":
    print("TRẠNG THÁI BẮT ĐẦU:")
    for row in START_STATE: print(row)
    print("\nTRẠNG THÁI ĐÍCH:")
    for row in GOAL_STATE: print(row)
    print("="*30)

    # 1. Chạy BFS
    bfs_path = solve_bfs(START_STATE, GOAL_STATE)
    print_solution(bfs_path)

    # 2. Chạy DFS
    # Lưu ý: DFS có thể ra kết quả rất dài hoặc không tìm thấy nếu giới hạn quá thấp
    dfs_path = solve_dfs(START_STATE, GOAL_STATE, limit=1000)
    print_solution(dfs_path)