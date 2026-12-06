import numpy as np
from usearch.index import Index, MetricKind
from ..base.module import BaseANN

#Comienzo del flujo y ya
class HNSWOriginal(BaseANN):
    def __init__(self, metric, params):
        self.M = params["M"]
        self.efC = params["efC"]
        self.distancias = 0
    #add
    def fit(self, X):
        self.index = Index(ndim=X.shape[1], metric=MetricKind.L2sq, dtype="f32",
                           connectivity=self.M, expansion_add=self.efC)
        self.index.add(np.arange(len(X)), np.asarray(X, dtype=np.float32), threads=1)

    def set_query_arguments(self, ef):
        self.index.expansion_search = ef
        self.distancias = 0
        self.name = f"hnsw-original M={self.M} efC={self.efC} ef={ef}"
    #search
    def query(self, v, n):
        r = self.index.search(np.asarray(v, dtype=np.float32), n, threads=1)
        self.distancias += r.computed_distances
        return r.keys

    def get_additional(self):
        return {"dist_comps": self.distancias}

    def freeIndex(self):
        del self.index
