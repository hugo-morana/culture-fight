import Foundation

/// L'adversaire contrôlé par l'app.
struct IAAdverse: Sendable {
    enum Niveau: String, CaseIterable, Identifiable, Sendable {
        case facile = "Facile"
        case moyen = "Moyen"
        case difficile = "Difficile"

        var id: String { rawValue }

        /// Chance de bonne réponse en difficulté 1, sans affinité.
        var tauxBase: Double {
            switch self {
            case .facile: return 0.65
            case .moyen: return 0.8
            case .difficile: return 0.92
            }
        }
    }

    let niveau: Niveau

    /// Chance de bonne réponse en QCM à 4 choix. Perd 10 points de réussite par niveau de difficulté.
    func chance(question: Question, affinite: Affinite) -> Double {
        var chance = niveau.tauxBase - 0.1 * Double(question.difficulte - 1)
        switch affinite {
        case .specialite: chance += 0.15
        case .famille: chance += 0.08
        case .domaine: chance += 0.04
        case .aucune: break
        }
        return min(0.98, max(0.15, chance))
    }

    /// Part des questions dont l'IA sait vraiment la réponse : en QCM à 4 choix, chance = k + (1 − k)/4.
    private func savoir(question: Question, affinite: Affinite) -> Double {
        max(0, (chance(question: question, affinite: affinite) - 0.25) / 0.75)
    }

    /// Duo, Carré ou Sans filet : Sans filet quand elle est sûre d'elle, Duo quand elle doute, Carré sinon
    /// (même logique que outils/simulation.py).
    func choisirMode(question: Question, affinite: Affinite, sansFiletPossible: Bool) -> ModeReponse {
        let k = savoir(question: question, affinite: affinite)
        if sansFiletPossible, k >= 0.8, Double.random(in: 0..<1) < 0.7 { return .sansFilet }
        if k < 0.4, Double.random(in: 0..<1) < 0.6 { return .duo }
        return .carre
    }

    /// Réponse de l'IA selon sa façon de répondre. En Sans filet, une erreur vaut −1 (aucun choix).
    func repondre(question: Question, affinite: Affinite, retires: Set<Int>, mode: ModeReponse) -> Int {
        let k = savoir(question: question, affinite: affinite)
        switch mode {
        case .carre:
            return repondre(question: question, affinite: affinite, retires: retires)
        case .duo:
            if Double.random(in: 0..<1) < k + (1 - k) / 2 { return question.bonneReponse }
        case .sansFilet:
            return Double.random(in: 0..<1) < 0.9 * k ? question.bonneReponse : -1
        }
        let fausses = question.choix.indices.filter { $0 != question.bonneReponse && !retires.contains($0) }
        return fausses.randomElement() ?? question.bonneReponse
    }

    /// Index choisi par l'IA en QCM à 4 choix.
    func repondre(question: Question, affinite: Affinite, retires: Set<Int>) -> Int {
        let chance = chance(question: question, affinite: affinite)
        if Double.random(in: 0..<1) < chance { return question.bonneReponse }
        let fausses = question.choix.indices.filter { $0 != question.bonneReponse && !retires.contains($0) }
        return fausses.randomElement() ?? question.bonneReponse
    }

    /// Temps de réflexion, en secondes : plus l'IA est forte, plus elle répond vite
    /// (et plus elle profite du bonus de vitesse).
    func delaiReponse() -> Double {
        switch niveau {
        case .facile: return Double.random(in: 6.0...12.0)
        case .moyen: return Double.random(in: 4.0...9.0)
        case .difficile: return Double.random(in: 2.0...6.0)
        }
    }

    func choisirEquipe(parmi catalogue: [ModeleCombattant]) -> [ModeleCombattant] {
        Array(catalogue.shuffled().prefix(Regles.tailleEquipe))
    }
}
