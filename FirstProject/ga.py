import random
import math
import time

# ==========================
# 1️⃣ HÀM TÍNH KHOẢNG CÁCH
# ==========================
def euclidean_distance(a, b):
    """Tính khoảng cách Euclid giữa 2 điểm"""
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

# ==========================
# 2️⃣ KHỞI TẠO DỮ LIỆU
# ==========================
def create_distance_matrix(cities):
    """Tạo ma trận khoảng cách giữa các thành phố"""
    n = len(cities)
    matrix = [[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            matrix[i][j] = euclidean_distance(cities[i], cities[j])
    return matrix

# ==========================
# 3️⃣ HÀM ĐÁNH GIÁ FITNESS
# ==========================
def tour_length(tour, dist_matrix):
    """Tổng chiều dài tour"""
    length = 0.0
    for i in range(len(tour)):
        length += dist_matrix[tour[i]][tour[(i+1) % len(tour)]]
    return length

def fitness(tour, dist_matrix):
    """Độ thích nghi = 1 / độ dài"""
    return 1.0 / (tour_length(tour, dist_matrix) + 1e-6)

# ==========================
# 4️⃣ KHỞI TẠO QUẦN THỂ
# ==========================
def init_population(pop_size, num_cities):
    """Tạo quần thể ban đầu"""
    population = []
    base = list(range(num_cities))
    for _ in range(pop_size):
        individual = base[:]
        random.shuffle(individual)
        population.append(individual)
    return population

# ==========================
# 5️⃣ CHỌN LỌC (TOURNAMENT)
# ==========================
def tournament_selection(population, dist_matrix, k=3):
    """Chọn ra cá thể tốt nhất trong k cá thể ngẫu nhiên"""
    selected = random.sample(population, k)
    selected.sort(key=lambda t: tour_length(t, dist_matrix))
    return selected[0][:]

# ==========================
# 6️⃣ LAI GHÉP (ORDER CROSSOVER - OX)
# ==========================
def order_crossover(parent1, parent2):
    """Thực hiện lai ghép theo phương pháp OX"""
    n = len(parent1)
    start, end = sorted(random.sample(range(n), 2))
    child = [None] * n
    child[start:end] = parent1[start:end]
    
    ptr = end
    for gene in parent2:
        if gene not in child:
            if ptr >= n:
                ptr = 0
            child[ptr] = gene
            ptr += 1
    return child

# ==========================
# 7️⃣ ĐỘT BIẾN (SWAP MUTATION)
# ==========================
def mutate(tour, mutation_rate=0.05):
    """Đột biến bằng cách hoán đổi 2 thành phố"""
    for i in range(len(tour)):
        if random.random() < mutation_rate:
            j = random.randint(0, len(tour)-1)
            tour[i], tour[j] = tour[j], tour[i]

# ==========================
# 8️⃣ GIẢI THUẬT CHÍNH
# ==========================
def genetic_algorithm_tsp(cities, pop_size=100, generations=500, crossover_rate=0.9, mutation_rate=0.05, elite_size=2):
    num_cities = len(cities)
    dist_matrix = create_distance_matrix(cities)
    population = init_population(pop_size, num_cities)

    best_tour = min(population, key=lambda t: tour_length(t, dist_matrix))
    best_distance = tour_length(best_tour, dist_matrix)

    for gen in range(generations):
        new_population = []

        population.sort(key=lambda t: tour_length(t, dist_matrix))
        new_population.extend(population[:elite_size])

        while len(new_population) < pop_size:
            parent1 = tournament_selection(population, dist_matrix)
            parent2 = tournament_selection(population, dist_matrix)

            if random.random() < crossover_rate:
                child = order_crossover(parent1, parent2)
            else:
                child = parent1[:]

            mutate(child, mutation_rate)
            new_population.append(child)

        population = new_population

        # Cập nhật best
        current_best = min(population, key=lambda t: tour_length(t, dist_matrix))
        current_distance = tour_length(current_best, dist_matrix)
        if current_distance < best_distance:
            best_tour = current_best
            best_distance = current_distance

        # In thông tin từng thế hệ
        if (gen + 1) % 50 == 0 or gen == 0:
            print(f"Thế hệ {gen+1:3d} | Khoảng cách tốt nhất: {best_distance:.3f}")

    return best_tour, best_distance

# ==========================
# 9️⃣ CHẠY THỬ
# ==========================
if __name__ == "__main__":
    random.seed(42)
    # Tạo 10 thành phố ngẫu nhiên (tọa độ trong khoảng [0,100])
    cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(10)]

    start = time.time()
    best_tour, best_dist = genetic_algorithm_tsp(
        cities, pop_size=200, generations=500, crossover_rate=0.9, mutation_rate=0.03, elite_size=3
    )
    end = time.time()

    print(f"Tuyến đường tốt nhất: {best_tour}")
    print(f"Tổng khoảng cách: {best_dist:.3f}")
    print(f"Thời gian chạy: {end - start:.2f}s")