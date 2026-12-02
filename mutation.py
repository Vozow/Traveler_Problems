import random as rand


def mutation_echange(child):
    new_child = child.copy()
    idx1 = rand.randint(0, len(new_child) - 1)
    idx2 = rand.randint(0, len(new_child) - 1)

    new_child[idx1], new_child[idx2] = new_child[idx2], new_child[idx1]

    return new_child

def mutation_2opt(child):
    if len(child) < 4:
        return mutation_echange(child)

    a = rand.randint(0, len(child) - 3)
    b = a + 1
    c = rand.randint(b, len(child) - 2)
    d = c + 1

    new_child = child.copy()
    new_child[b:d] = new_child[b:d][::-1]

    return new_child


def mutation_3opt(child):
    if len(child) < 6:
        return mutation_2opt(child)

    a = rand.randint(0, len(child) - 6)
    b = a + 1

    c = rand.randint(b + 1, len(child) - 4)
    d = c + 1

    e = rand.randint(d + 1, len(child) - 2)
    f = e + 1

    new_child = child.copy()

    new_child[b:d] = new_child[b:d][::-1]
    new_child[d:f] = new_child[d:f][::-1]

    return new_child
