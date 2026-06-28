from benchmark.sphere import sphere
from algorithms.random_search import RandomSearch

optimizer = RandomSearch(
    objective_function=sphere,
    lower_bound=-10,
    upper_bound=10,
    dimension=2,
    max_iterations=1000
)

optimizer.optimize()