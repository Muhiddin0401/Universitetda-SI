import numpy as np


class DBSCAN:
    """
    DBSCAN (Density-Based Spatial Clustering of Applications with Noise)
    Faqat numpy kutibxonasidan foydalanib yozilgan.

    Parametrlar:
        eps      : nuqtalar orasidagi maksimal masofa (radius)
        min_pts  : yadro nuqtasi bo'lishi uchun minimal qo'shnilar soni
    """

    NOISE = -1
    UNVISITED = 0

    def __init__(self, eps: float = 0.5, min_pts: int = 5):
        if eps <= 0:
            raise ValueError("eps musbat son bo'lishi kerak")
        if min_pts < 1:
            raise ValueError("min_pts kamida 1 bo'lishi kerak")
        self.eps = eps
        self.min_pts = min_pts

        self.labels_ = None          # har bir nuqtaning klaster yorlig'i
        self.core_sample_indices_ = None  # yadro nuqtalar indekslari
        self.n_clusters_ = 0

    # ------------------------------------------------------------------
    # Ichki yordamchi metodlar
    # ------------------------------------------------------------------

    def _euclidean_distance(self, X: np.ndarray) -> np.ndarray:
        """
        Barcha nuqtalar juftlari orasidagi Evklid masofasini hisoblaydi.
        Natija: (n, n) o'lchamli masofa matritsasi.
        """
        # ||a - b||^2 = ||a||^2 + ||b||^2 - 2*(a . b)
        sq_norms = np.sum(X ** 2, axis=1)                     # (n,)
        dot = X @ X.T                                          # (n, n)
        dist_sq = sq_norms[:, None] + sq_norms[None, :] - 2 * dot
        # manfiy qiymatlarga ruxsat bermaylik (sonli xatolar tufayli)
        np.clip(dist_sq, 0, None, out=dist_sq)
        return np.sqrt(dist_sq)                                # (n, n)

    def _region_query(self, dist_matrix: np.ndarray, point_idx: int) -> np.ndarray:
        """eps radiusidagi barcha qo'shni indekslarni qaytaradi."""
        return np.where(dist_matrix[point_idx] <= self.eps)[0]

    def _expand_cluster(
        self,
        labels: np.ndarray,
        dist_matrix: np.ndarray,
        point_idx: int,
        neighbors: np.ndarray,
        cluster_id: int,
    ) -> None:
        """BFS orqali klasterni kengaytiradi."""
        labels[point_idx] = cluster_id

        # to'g'ridan-to'g'ri to'plamdan foydalanish uchun Python set ishlatamiz
        # (faqat indekslar - kichik yordamchi tuzilma, katta numpy massivi emas)
        seeds = set(neighbors.tolist())
        seeds.discard(point_idx)

        while seeds:
            current = seeds.pop()

            if labels[current] == self.NOISE:
                labels[current] = cluster_id

            if labels[current] != self.UNVISITED:
                continue

            labels[current] = cluster_id
            current_neighbors = self._region_query(dist_matrix, current)

            if current_neighbors.size >= self.min_pts:
                # yangi yadro nuqta - uning qo'shnilarini ham qo'shamiz
                for nb in current_neighbors:
                    if labels[nb] == self.UNVISITED or labels[nb] == self.NOISE:
                        seeds.add(nb)

    # ------------------------------------------------------------------
    # Asosiy fit metodi
    # ------------------------------------------------------------------

    def fit(self, X: np.ndarray) -> "DBSCAN":
        """
        Ma'lumotlarga DBSCAN algoritmini qo'llaydi.

        Parametr:
            X : (n_samples, n_features) o'lchamli numpy massivi

        Qaytaradi:
            self
        """
        X = np.asarray(X, dtype=float)
        if X.ndim != 2:
            raise ValueError("X 2-o'lchamli massiv bo'lishi kerak")

        n = X.shape[0]
        labels = np.full(n, self.UNVISITED, dtype=int)

        # Masofa matritsasini bir marta hisoblaymiz
        dist_matrix = self._euclidean_distance(X)

        cluster_id = 0
        core_indices = []

        for i in range(n):
            if labels[i] != self.UNVISITED:
                continue  # allaqachon tashrif buyurilgan

            neighbors = self._region_query(dist_matrix, i)

            if neighbors.size < self.min_pts:
                labels[i] = self.NOISE   # shovqin nuqtasi
            else:
                # Yangi klaster boshlash
                cluster_id += 1
                core_indices.append(i)
                self._expand_cluster(labels, dist_matrix, i, neighbors, cluster_id)

        # Shovqin nuqtalarini -1 ga o'rnatamiz
        labels[labels == self.UNVISITED] = self.NOISE
        # Klaster yorliqlarini 0-dan boshlaymiz (scikit-learn uslubida)
        mask = labels > 0
        labels[mask] -= 1

        self.labels_ = labels
        self.core_sample_indices_ = np.array(core_indices, dtype=int)
        self.n_clusters_ = cluster_id

        return self

    def fit_predict(self, X: np.ndarray) -> np.ndarray:
        """fit() + labels_ ni qaytaradi."""
        return self.fit(X).labels_


# ======================================================================
# Namuna: sun'iy ma'lumotlar bilan sinab ko'rish
# ======================================================================

def make_blobs(centers, n_per_cluster=80, std=0.4, seed=42):
    """Oddiy klaster ma'lumotlarini yaratadi (faqat numpy)."""
    rng = np.random.default_rng(seed)
    parts = []
    for cx, cy in centers:
        pts = rng.normal(loc=[cx, cy], scale=std, size=(n_per_cluster, 2))
        parts.append(pts)
    # shovqin nuqtalari
    noise = rng.uniform(-6, 6, size=(30, 2))
    return np.vstack(parts + [noise])


if __name__ == "__main__":
    # 1. Ma'lumotlarni yaratish
    centers = [(-3, -3), (0, 3), (4, -1)]
    X = make_blobs(centers, n_per_cluster=80, std=0.5)
    print(f"Ma'lumotlar o'lchami : {X.shape}")

    # 2. DBSCAN ni ishga tushirish
    model = DBSCAN(eps=0.9, min_pts=5)
    labels = model.fit_predict(X)

    # 3. Natijalarni chiqarish
    unique, counts = np.unique(labels, return_counts=True)
    print(f"\nTopilgan klasterlar soni : {model.n_clusters_}")
    print(f"Yadro nuqtalar soni      : {len(model.core_sample_indices_)}")
    print("\nKlaster  |  Nuqtalar soni")
    print("-" * 28)
    for lbl, cnt in zip(unique, counts):
        name = f"Shovqin" if lbl == -1 else f"Klaster {lbl}"
        print(f"  {name:<16}  {cnt}")

    # 4. Oddiy ASCII vizualizatsiya (ixtiyoriy)
    print("\n--- Klaster taqsimoti (ASCII) ---")
    for lbl in sorted(set(labels)):
        mask = labels == lbl
        cx, cy = X[mask].mean(axis=0)
        name = "Shovqin" if lbl == -1 else f"Klaster {lbl}"
        print(f"  {name:<12}  markaz=({cx:+.2f}, {cy:+.2f})  n={mask.sum()}")