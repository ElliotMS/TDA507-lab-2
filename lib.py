# Elliot Markström Stenhammar

from math import sqrt, acos, degrees

class Atom:
    def __init__(self, atom_id, x, y, z):
        self.id = atom_id
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f'{self.id}'

    def distance_to(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        dz = self.z - other.z
        return sqrt(dx**2 + dy**2 + dz**2)
    
    def pseudo_valence_angle(self, atom1, atom3):
        v1 = (atom1.x - self.x, atom1.y - self.y, atom1.z - self.z)
        v2 = (atom3.x - self.x, atom3.y - self.y, atom3.z - self.z)

        dot = sum(a*b for a, b in zip(v1, v2))
        mag1 = sqrt(sum(a*a for a in v1))
        mag2 = sqrt(sum(a*a for a in v2))

        angle_rad = acos(max(min(dot / (mag1 * mag2), 1.0), -1.0))

        return degrees(angle_rad)

def import_data(filename):
    with open("data/"+filename, "r") as file:
        lines = file.readlines()
        atoms = []
        for line in lines:
            parts = line.strip().split()
            id = int(parts[0])
            x, y, z = map(float, parts[1:4])
            atoms.append(Atom(id, x, y, z))
    return atoms

def build_adjacency_graph(atoms):
    graph = {i: [] for i in atoms}
    for i in atoms:
        for j in atoms:
            if i != j:
                d = i.distance_to(j)
                if abs(d - 3.8) < 0.1:
                    graph[i].append(j)
    graph = {k: v for k, v in graph.items() if len(v) != 0}
    return graph

def find_termini(graph):
    return [n for n in graph if len(graph[n]) == 1]