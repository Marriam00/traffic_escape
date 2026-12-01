import random
import time
import game


def simulate(chromosome, cars):
    # Play the sequence. Pressing a car that already left is ignored.
    remaining = set(cars)
    hearts = game.START_HEARTS
    moves = []
    for car in chromosome:
        if hearts == 0 or not remaining:
            break
        if car not in remaining:
            continue
        moves.append(car)
        if game.can_exit(car, remaining):
            remaining.discard(car)
        else:
            hearts -= 1
    return remaining, hearts, moves


def fitness(remaining, hearts, total):
    # More cars removed is much better; spare hearts break ties.
    return (total - len(remaining)) * 10 + hearts


def tournament(scored, rng, k=3):
    return max(rng.sample(scored, k), key=lambda item: item[0])[1]


def genetic(pop_size=100, generations=300, mutation_rate=0.1, seed=None):
    start_time = time.perf_counter()
    rng = random.Random(seed)
    cars = sorted(game.blocked_by)       # read the CURRENT level
    length = 3 * len(cars)

    population = [[rng.choice(cars) for _ in range(length)] for _ in range(pop_size)]
    evaluations = 0

    for _ in range(generations):
        scored = []
        for chromosome in population:
            remaining, hearts, moves = simulate(chromosome, cars)
            evaluations += 1
            if not remaining:
                return moves, evaluations, time.perf_counter() - start_time
            scored.append((fitness(remaining, hearts, len(cars)), chromosome))

        scored.sort(key=lambda item: item[0], reverse=True)
        new_population = [c for _, c in scored[:2]]       # elitism: keep the 2 best

        while len(new_population) < pop_size:
            parent1 = tournament(scored, rng)
            parent2 = tournament(scored, rng)
            cut = rng.randint(1, length - 1)               # one-point crossover
            child = parent1[:cut] + parent2[cut:]
            child = [rng.choice(cars) if rng.random() < mutation_rate else gene
                     for gene in child]                    # mutation
            new_population.append(child)

        population = new_population

    return None, evaluations, time.perf_counter() - start_time