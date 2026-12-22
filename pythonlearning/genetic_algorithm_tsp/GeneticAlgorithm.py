import random
import Chromosome as ch


def create_random_list(n_list):
    start = n_list[0]
    temp = n_list[1:]
    temp = random.sample(temp, len(temp))

    temp.insert(0, start)
    temp.append(start)
    return temp


def create_greedy_list(n_list):
    """Build a closed Nearest-Neighbor greedy tour [start, ..., start]."""
    start = n_list[0]
    unvisited = list(n_list[1:])
    current = start
    tour = [start]

    while unvisited:
        cur_idx = current.id - 1
        row = ch.matrix[cur_idx]
        nearest_pos = min(
            range(len(unvisited)),
            key=lambda i: row[unvisited[i].id - 1],
        )
        current = unvisited.pop(nearest_pos)
        tour.append(current)

    tour.append(start)
    return tour


def initialization(data, pop_size):
    initial_population = []
    for _ in range(pop_size):
        temp = create_random_list(data)
        initial_population.append(ch.Chromosome(temp))
    return initial_population


def initialization_greedy_and_random(data, pop_size):
    """Initialize 1 individual using Greedy TSP and the rest randomly."""
    if pop_size <= 0:
        return []
    greedy_tour = create_greedy_list(data)
    initial_population = [ch.Chromosome(greedy_tour)]
    for _ in range(pop_size - 1):
        temp = create_random_list(data)
        initial_population.append(ch.Chromosome(temp))
    return initial_population


def selection(population):
    candidate_1, candidate_2, candidate_3, candidate_4 = random.sample(population, 4)

    winner = candidate_1
    if candidate_2.fitness_value > winner.fitness_value:
        winner = candidate_2
    if candidate_3.fitness_value > winner.fitness_value:
        winner = candidate_3
    if candidate_4.fitness_value > winner.fitness_value:
        winner = candidate_4
    return winner


def crossover_mix(p_1, p_2):
    one_point = random.randint(2, len(p_1.chromosome) - 2)

    child_1 = p_1.chromosome[1:one_point]
    child_2 = p_2.chromosome[1:one_point]

    set_1 = set(child_1)
    set_2 = set(child_2)

    child_1_remain = [item for item in p_2.chromosome[1:-1] if item not in set_1]
    child_2_remain = [item for item in p_1.chromosome[1:-1] if item not in set_2]

    child_1 += child_1_remain
    child_2 += child_2_remain

    child_1.insert(0, p_1.chromosome[0])
    child_1.append(p_1.chromosome[0])

    child_2.insert(0, p_2.chromosome[0])
    child_2.append(p_2.chromosome[0])

    return child_1, child_2


def mutationo(chromosome):
    mutation_index_1, mutation_index_2 = random.sample(range(1, len(chromosome) - 1), 2)
    chromosome[mutation_index_1], chromosome[mutation_index_2] = (
        chromosome[mutation_index_2],
        chromosome[mutation_index_1],
    )
    return chromosome


def mutation(chromosome):
    idx_1, idx_2 = random.sample(range(1, len(chromosome) - 1), 2)
    begin = min(idx_1, idx_2)
    end = max(idx_1, idx_2)
    chromosome[begin : end + 1] = chromosome[begin : end + 1][::-1]
    return chromosome


def find_best(generation):
    best = generation[0]
    for n in range(1, len(generation)):
        if generation[n].cost < best.cost:
            best = generation[n]
    return best


def find_three_best(generation):
    if not generation:
        return []
    return sorted(generation, key=lambda indiv: indiv.cost)[:3]


def create_new_generation(previous_generation, mutation_rate):
    target_size = len(previous_generation)
    new_generation = list(find_three_best(previous_generation))

    while len(new_generation) < target_size:
        parent_1 = selection(previous_generation)
        parent_2 = selection(previous_generation)

        child_1, child_2 = crossover_mix(parent_1, parent_2)
        if random.random() < mutation_rate:
            child_1 = mutation(child_1)

        new_generation.append(ch.Chromosome(child_1))
        if len(new_generation) < target_size:
            new_generation.append(ch.Chromosome(child_2))

    return new_generation
