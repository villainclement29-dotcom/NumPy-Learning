from src.data_io import load_scores
from src.stats import subject_means, student_means, best_student_idx
from src.simulate import add_integer_noise, curve_scores, balanced_means as Equilbrage

def main():
    names, scores = load_scores()

    print(scores.shape, scores.dtype)
    classMean = scores.mean(axis=None)
    print("moyenne de la classe : ", classMean)
    print("moyenne par matiere : ", subject_means(scores))
    print("moyenne par etudiants : ", student_means(scores))

    BestStudent = best_student_idx(student_means(scores))
    print("meilleur etudiant : ", names[BestStudent], "avec une moyenne de ", student_means(scores)[BestStudent])

    #ajoute du bruit aux notes permettant de simuler des erreurs de notation
    noisy_scores = add_integer_noise(scores, seed=42)
    print("score avec bruit", noisy_scores)

    #equilibre les notes a 14
    curved_scores = curve_scores(noisy_scores, target_mean=14.0)
    print("score avec moyenne courbe", curved_scores)

    #equilibre les moyennes inferieures a la moyenne de la classe
    print("moyenne equilibree : ", Equilbrage(scores, classMean))

if __name__ == "__main__":
    main()
