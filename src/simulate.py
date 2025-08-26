import numpy as np

def add_integer_noise(scores: np.ndarray, low: int = -2, high: int = 3, seed: int | None = None) -> np.ndarray:

    rng = np.random.default_rng(seed)
    noise = rng.integers(low, high, size=scores.shape)
    noisy_scores = scores + noise
    return np.clip(noisy_scores, 0, 20)

def curve_scores(scores: np.ndarray, target_mean: float = 12.0) -> np.ndarray:

    x = scores.astype(np.float64, copy=False)
    b = target_mean - x.mean()
    y = np.clip(x + b, 0, 20)
    return y

def balanced_means(scores: np.ndarray, target_mean) -> np.ndarray:
    new_scores = scores.copy().astype(float)

    for j in range(new_scores.shape[1]):  
        col_mean = new_scores[:, j].mean()
        if col_mean < target_mean:
            delta = target_mean - col_mean
            new_scores[:, j] = np.clip(new_scores[:, j] + delta, 0, 20)

    return new_scores