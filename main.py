import argparse, random, json

def generate(nodes, prob, seed):
    random.seed(seed)
    edges = []
    for i in range(nodes):
        for j in range(i + 1, nodes):
            if random.random() < prob:
                edges.append([i, j])
    return {
        "nodes": list(range(nodes)),
        "edges": edges
    }

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--nodes", type=int, default=10)
    p.add_argument("--prob", type=float, default=0.2)
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args()

    net = generate(args.nodes, args.prob, args.seed)
    print(json.dumps(net, indent=2))
