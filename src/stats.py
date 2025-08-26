import numpy as np
from sympy.abc import x

def subject_means(scores: np.ndarray) -> np.ndarray:
    average_per_subject = np.mean(scores, axis=0)
    return average_per_subject

def student_means(scores: np.ndarray) -> np.ndarray:
    average_per_student = np.mean(scores, axis=1)
    return average_per_student

def best_student_idx(student_means_1d: np.ndarray) -> int:
    best_idx = np.argmax(student_means_1d)
    return best_idx

def normalize_minmax(x: np.ndarray, axis: int | None = None, eps: float = 1e-12) -> np.ndarray:
    min = np.min(x, axis=axis, keepdims=True)
    max = np.max(x, axis=axis, keepdims=True)
    return (x - min) / (max - min + eps)
