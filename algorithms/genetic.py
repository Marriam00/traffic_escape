# Genetic algorithm: it evolves SEQUENCES of button presses.
# Chromosome = list of cars to press in order (repeats allowed).

import random
import time
from game import blocked_by, can_exit, START_HEARTS

CARS = sorted(blocked_by)


def simulate(chromosome):
    # Play the sequence on the game. Pressing a car that already left is ignored.
    remaining = set(CARS)
    hearts = START_HEARTS
    moves = []                       # presses that actually happened
    for car in chromosome:
        if hearts == 0 or not remaining:
            break
        if car not in remaining:
            continue
        moves.append(car)
        if can_exit(car, remaining):
            remaining.discard(car)
        else:
            hearts -= 1
    return remaining, hearts, moves


def fitness(remaining, hearts):
    # More cars removed is much better; spare hearts break ties.
    return (len(CARS) - len(remaining)) * 10 + hearts


def tournament(scored, rng, k=3):
    # Pick k random individuals and return the best one.
    return max(rng.sample(scored, k), key=lambda item: item[0])[1]


def genetic(pop_size=100, generations=300, mutation_rate=0.1, seed=None):
    start_time = time.time()
    rng = random.Random(seed)
    length = 3 * len(CARS)           # chromosome length

    population = [[rng.choice(CARS) for _ in range(length)] for _ in range(pop_size)]
    evaluations = 0

    for _ in range(generations):
        scored = []
        for chromosome in population:
            remaining, hearts, moves = simulate(chromosome)
            evaluations += 1
            if not remaining:        # solved: the board is empty
                return moves, evaluations, time.time() - start_time
            scored.append((fitness(remaining, hearts), chromosome))

        scored.sort(key=lambda item: item[0], reverse=True)
        new_population = [c for _, c in scored[:2]]       # elitism: keep the 2 best

        while len(new_population) < pop_size:
            parent1 = tournament(scored, rng)
            parent2 = tournament(scored, rng)
            cut = rng.randint(1, length - 1)               # one-point crossover
            child = parent1[:cut] + parent2[cut:]
            child = [rng.choice(CARS) if rng.random() < mutation_rate else gene
                     for gene in child]                    # mutation
            new_population.append(child)

        population = new_population

    return None, evaluations, time.time() - start_time     # not solved