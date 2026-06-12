# Elliot Markström Stenhammar

from lib import import_data, build_adjacency_graph, find_termini

def trace(graph):
    start = find_termini(graph)[0]

    path = [start]
    prev = []
    current = start

    while True:
        neighbours = [i for i in graph[current] if i not in prev]
        if not neighbours:
            break
        neighbour = neighbours[0] # should only be one neighbour 
        path.append(neighbour)
        prev.append(current)
        current = neighbour

    return path

if __name__ == '__main__':
    atoms = import_data("data_q1.txt")
    graph = build_adjacency_graph(atoms)
    chain = trace(graph)
    print(*chain, sep='\n')
    print()
    print(f'Total number of alpha-carbon atoms in the chain: {len(chain)}')