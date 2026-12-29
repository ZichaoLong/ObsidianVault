"""Figure registry and definition paths, relative to the figures directory."""

REGISTRY = {}
ARCH = '../constructions/weighted-propagation-learning-note.md'
ALLOC = '../components/selection/region-allocation-learning-note.md'
KV = '../components/memory/kv-memory-learning-note.md'
REC = '../components/memory/'


def register(name, title, sources, purpose, assumptions=()):
    def decorate(function):
        REGISTRY[name] = dict(title=title, sources=sources, purpose=purpose,
                              assumptions=list(assumptions), draw=function)
        return function
    return decorate
