import math

def calculate_distance(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def path_cost(path):
    return sum(calculate_distance(path[i], path[(i + 1) % len(path)]) for i in range(len(path)))

def paas_v4_1_final(nodes, initial_rings=6, overlap_threshold=15.0):
    if len(nodes) <= 2: return nodes
    xs, ys = [p[0] for p in nodes], [p[1] for p in nodes]
    center_idx = max(range(len(nodes)), key=lambda i: sum(1 for j in range(len(nodes)) if calculate_distance(nodes[i], nodes[j]) <= (max(xs)-min(xs))/5))
    cx, cy = nodes[center_idx]
    polar_nodes = []
    max_r = 0
    for x, y in nodes:
        r = math.hypot(x - cx, y - cy)
        dx, dy = x - cx, y - cy
        if dx >= 0 and dy >= 0: quad, pseudo = 0, dy / (dx + dy)
        elif dx < 0 and dy >= 0: quad, pseudo = 1, -dx / (-dx + dy)
        elif dx < 0 and dy < 0: quad, pseudo = 2, -dy / (-dx - dy)
        else: quad, pseudo = 3, dx / (dx - dy)
        polar_nodes.append({'coord': (x, y), 'r': r, 'quad': quad, 'pseudo': pseudo})
        if r > max_r: max_r = r
    rings = [[] for _ in range(initial_rings + 1)]
    thickness = max_r / initial_rings if max_r > 0 else 1
    for node in polar_nodes:
        rings[min(int(node['r'] / thickness), initial_rings)].append(node)
    adaptive_rings = []
    for ring in rings:
        if not ring: continue
        if adaptive_rings and (min(n['r'] for n in ring) - max(n['r'] for n in adaptive_rings[-1])) <= overlap_threshold:
            adaptive_rings[-1].extend(ring)
        else:
            adaptive_rings.append(ring)
    final_path = []
    for k, ring in enumerate(adaptive_rings):
        is_last = (k == len(adaptive_rings) - 1)
        if k % 2 == 0: sorted_ring = sorted(ring, key=lambda n: (n['quad'], n['pseudo'], n['r']))
        else: sorted_ring = sorted(ring, key=lambda n: (n['quad'], n['pseudo'], -n['r']), reverse=True)
        if is_last and final_path:
            start_node = final_path[0]
            best_idx = min(range(len(sorted_ring)), key=lambda i: calculate_distance(sorted_ring[i]['coord'], start_node))
            sorted_ring = sorted_ring[best_idx+1:] + sorted_ring[:best_idx+1]
        final_path.extend([n['coord'] for n in sorted_ring])
    return final_path

def two_opt_refinement(path):
    best_path, best_cost, improvement = path[:], path_cost(path), True
    while improvement:
        improvement = False
        for i in range(1, len(best_path) - 2):
            for j in range(i + 1, len(best_path)):
                if j - i == 1: continue
                new_path = best_path[:]
                new_path[i:j] = best_path[i:j][::-1]
                new_cost = path_cost(new_path)
                if new_cost < best_cost:
                    best_path, best_cost, improvement = new_path, new_cost, True
    return best_path

def hybrid_paas_2opt(nodes):
    return two_opt_refinement(paas_v4_1_final(nodes))