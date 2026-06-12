# Elliot Markström Stenhammar
from lib import import_data, build_adjacency_graph, find_termini

def dfs(graph):
    def all_paths(graph, start, prev=None):
        if prev is None:
            prev = []
        prev = prev + [start]

        nbrs = [n for n in graph[start] if n not in prev]

        if not nbrs:
            yield [start]
            return
        
        for nxt in nbrs:
            if len(prev) >= 2:
                a, b = prev[-2], prev[-1]
                c = nxt
                theta = b.pseudo_valence_angle(a, c)
                if theta < 75 or theta > 155:
                    continue

            for subpath in all_paths(graph, nxt, prev):
                yield [start] + subpath

    paths = []
    termini = find_termini(graph)
    for start in termini:
        for p in all_paths(graph, start):
            paths.append(p)

    longest_chain = max(paths, key=len)

    return longest_chain 

if __name__ == '__main__':
    atoms = import_data("data_q2.txt")
    graph = build_adjacency_graph(atoms)
    longest_chain = dfs(graph)
    print(*longest_chain, sep="\n")
    print()
    print(f'Total number of alpha-carbon atoms in the chain: {len(longest_chain)}')

