# Selbsttest der Kennzahl-Funktionen auf synthetischen Daten.
# Ausfuehren: python3 test_cluster_validation.py  (druckt OK je Test)
import numpy as np
from sklearn.datasets import make_blobs

from cluster_validation import align_labels, hopkins, neighborhood_purity


def test_align_labels_permutation():
    rng = np.random.default_rng(0)
    ref = rng.integers(0, 3, size=500)
    lab = np.array([2, 0, 1])[ref]  # gleiche Partition, andere Nummern
    aligned = align_labels(ref, lab)
    assert (aligned == ref).all(), "Permutierte Labels muessen auf Referenz mappen"


def test_hopkins_blobs_hoch():
    X, _ = make_blobs(n_samples=2000, centers=3, cluster_std=0.3, random_state=0)
    h = hopkins(X)
    assert h > 0.75, f"Hopkins auf klaren Blobs zu niedrig: {h:.3f}"


def test_hopkins_uniform_nahe_halb():
    rng = np.random.default_rng(0)
    X = rng.uniform(0, 1, size=(2000, 3))
    h = hopkins(X)
    assert 0.4 < h < 0.65, f"Hopkins auf Uniform nicht ~0.5: {h:.3f}"


def test_purity_blobs_hoch():
    X, y = make_blobs(n_samples=2000, centers=3, cluster_std=0.3, random_state=0)
    overall, per_cluster = neighborhood_purity(X, y)
    assert overall > 0.95, f"Reinheit auf klaren Blobs zu niedrig: {overall:.3f}"
    assert set(per_cluster) == {0, 1, 2}
    assert all(v > 0.9 for v in per_cluster.values())


def test_purity_zufallslabels_niedrig():
    rng = np.random.default_rng(0)
    X = rng.uniform(0, 1, size=(2000, 3))
    y = rng.integers(0, 4, size=2000)
    overall, _ = neighborhood_purity(X, y)
    assert overall < 0.4, f"Reinheit auf Zufallslabels zu hoch: {overall:.3f}"


if __name__ == "__main__":
    for fn in [test_hopkins_blobs_hoch, test_hopkins_uniform_nahe_halb,
               test_purity_blobs_hoch, test_purity_zufallslabels_niedrig,
               test_align_labels_permutation]:
        fn()
        print(f"OK  {fn.__name__}")
    print("Alle Tests bestanden.")
