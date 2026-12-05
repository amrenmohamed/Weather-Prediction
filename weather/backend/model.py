from collections import Counter
import numpy as np
import pandas as pd

def entropy(y):
    counts = Counter(y)
    total = len(y)
    return -sum((c/total) * np.log2(c/total) for c in counts.values() if c)

def info_gain(X_col, y):
    total_entropy = entropy(y)
    values = X_col.unique()
    weighted = 0.0
    for v in values:
        y_sub = y[X_col == v]
        weighted += (len(y_sub)/len(y)) * entropy(y_sub)
    return total_entropy - weighted

class ID3Tree:
    def __init__(self):
        self.tree = None
        self.features = None

    def fit(self, X, y):
        self.features = X.columns.tolist()
        self.tree = self._build_tree(X, y, self.features)

    def _majority(self, y):
        return Counter(y).most_common(1)[0][0]

    def _build_tree(self, X, y, features):
        if len(set(y)) == 1:
            return y.iloc[0]
        if not features:
            return self._majority(y)

        gains = {f: info_gain(X[f], y) for f in features}
        best = max(gains, key=gains.get)

        node = {
            "_feature": best,
            "_majority": self._majority(y),
            "_children": {}
        }

        for v in X[best].unique():
            mask = X[best] == v
            subtree = self._build_tree(X[mask], y[mask], [f for f in features if f != best]) if mask.sum() > 0 else self._majority(y)
            node["_children"][v] = subtree

        return node

    def predict_with_path(self, x):
        node = self.tree
        path = []
        while isinstance(node, dict) and "_feature" in node:
            feature = node["_feature"]
            value = x.get(feature)
            path.append({"feature": feature, "value": value})
            children = node["_children"]
            if value not in children:
                return node["_majority"], path + [{"fallback": node["_majority"]}]
            node = children[value]
        return node, path

def load_and_train(path="data.csv"):
    df = pd.read_csv(path)
    X = df[["Outlook", "Temperature", "Humidity", "Wind"]]
    y = df["Play"]
    model = ID3Tree()
    model.fit(X, y)
    return model