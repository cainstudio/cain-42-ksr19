def improve(parent, api, rng):
    n = api.n_tasks
    perm = list(range(n))
    rng.shuffle(perm)
    m = min(n, 5)
    cache = {}
    def sc(th, t):
        k = (api.key(th), t)
        if k not in cache:
            cache[k] = api.run(th, t)
        return cache[k]
    def tot(th, ts):
        return sum(sc(th, t) for t in ts)
    base = perm[:m]
    ext = perm[m:2 * m]
    if len(ext) == 0:
        ext = []
    cur = dict(parent)
    if api.left() < m:
        return cur
    tot(cur, base)
    tried = set()
    tried.add(api.key(cur))
    while api.left() >= 3 * m:
        nb = [c for c in api.neighbors(cur) if api.key(c) not in tried]
        if not nb:
            break
        cand = rng.choice(nb)
        tried.add(api.key(cand))
        a = tot(cand, base)
        b = tot(cur, base)
        if a > b:
            if ext and api.left() >= 2 * len(ext):
                a2 = a + tot(cand, ext)
                b2 = b + tot(cur, ext)
                if a2 > b2:
                    cur = cand
                    tried = set()
                    tried.add(api.key(cur))
            elif not ext:
                cur = cand
                tried = set()
                tried.add(api.key(cur))
    return cur
