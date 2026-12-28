TOP = ["graphql", "api/graphql", "graphiql", "v1/graphql", "gql",
       "query", "playground", "graphql/console", "altair", "explorer",
       "api", "graph", "v2/graphql", "api/v1/graphql", "api/v2/graphql",
       "graphql/v1", "api/gql", "voyager", "apollo"]

BASES = ["graphql", "graphiql", "gql", "playground", "altair",
         "explorer", "voyager", "apollo", "graph", "query", "api"]

def base_rank(p):
    for i, b in enumerate(BASES):
        if b in p:
            return i
    return len(BASES)

def key(p):
    top = TOP.index(p) if p in TOP else len(TOP)
    return (top, p.strip("/").count("/"), base_rank(p), len(p), p)

with open("wordlists/graphql.txt") as f:
    paths = {line.strip() for line in f if line.strip()}

with open("wordlists/graphql.txt", "w") as f:
    f.write("\n".join(sorted(paths, key=key)))

print(len(paths), "paths sorted")
