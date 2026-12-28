from itertools import product

bases = ["graphql", "graphiql", "gql", "graph", "query", "api",
         "playground", "explorer", "altair", "voyager", "apollo"]

prefixes = ["", "api/", "api/v1/", "api/v2/", "api/v3/", "v1/", "v2/",
            "v3/", "v4/", "backend/", "admin/", "internal/", "public/",
            "gateway/", "service/", "app/", "web/", "cms/", "mobile/"]

suffixes = ["", "/", "/console", "/schema", "/schema.json", "/playground",
            "/explorer", "/query", "/batch", ".json", ".php"]

extras = ["_graphql", ".well-known/graphql", "index.php?graphql",
          "hasura/v1/graphql", "v1alpha1/graphql", "v1beta1/relay",
          "graphql-engine/v1/graphql", "admin/api/graphql.json",
          "wp/graphql", "graphql/v1", "api/graphql/v1", "apollo-server",
          "stargate/graphql", "federation/graphql"]

paths = {p + b + s for p, b, s in product(prefixes, bases, suffixes)}
paths.update(extras)

with open("wordlists/graphql.txt", "w") as f:
    f.write("\n".join(sorted(paths)))

print(len(paths), "paths")
