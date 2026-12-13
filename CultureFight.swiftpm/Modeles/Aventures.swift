import Foundation
import UIKit

/// Les Aventures de Culturia (tâche 149) : des histoires en cases façon BD entre combattants
/// (`Resources/aventures.json`, format décrit dans `outils/FORMAT.md`, contrôlé par `outils/verifier.py`).
/// Un chapitre s'ouvre après un nombre de victoires ; il se termine par 3 questions qui rapportent
/// des Pièces et du Savoir la première fois.
struct BulleAventure: Decodable, Sendable, Hashable {
    let combattant: String
    let texte: String

    var modele: ModeleCombattant? { Catalogue.modele(combattant) }
}

struct CaseAventure: Decodable, Sendable, Hashable {
    let lieu: String
    let narration: String
    let bulles: [BulleAventure]
}

struct FaitAventure: Decodable, Sendable, Hashable {
    let texte: String
    let source: String
}

struct QuestionAventure: Decodable, Sendable, Hashable {
    let enonce: String
    let bonne: String
    let faux: [String]
    let explication: String
    let source: String

    /// Les 4 choix, mélangés une fois pour toutes par question (même ordre à chaque affichage).
    var choix: [String] {
        var generateur = GenerateurStable(graine: enonce)
        return ([bonne] + faux).shuffled(using: &generateur)
    }
}

struct Aventure: Decodable, Sendable, Identifiable, Hashable {
    struct Deblocage: Decodable, Sendable, Hashable { let victoires: Int }

    let id: String
    let titre: String
    /// `chaine`, `palais` ou `points`.
    let type: String
    let objectif: String
    let pays: String
    let lieu: String
    let ordre: Int
    let combattants: [String]
    let deblocage: Deblocage
    let cases: [CaseAventure]
    let faits: [FaitAventure]
    let quiz: [QuestionAventure]

    var nomType: String {
        switch type {
        case "chaine": return "Chaîne mémotechnique"
        case "palais": return "Palais mental"
        default: return "Points culturels"
        }
    }

    var symboleType: String {
        switch type {
        case "chaine": return "link"
        case "palais": return "building.columns.fill"
        default: return "person.2.wave.2.fill"
        }
    }

    var paysDuMonde: PaysDuMonde? { Univers.pays(pays) }

    /// Illustration de la case `numero` (à partir de 1) : `Resources/aventure-<id>-<NN>.jpg`, ou nil si elle manque encore.
    func illustration(case numero: Int) -> UIImage? {
        let nom = String(format: "aventure-%@-%02d", id, numero)
        guard let url = Bundle.module.url(forResource: nom, withExtension: "jpg") else { return nil }
        return UIImage(contentsOfFile: url.path)
    }
    var modeles: [ModeleCombattant] { combattants.compactMap { Catalogue.modele($0) } }
}

enum Aventures {
    /// Pièces et Savoir de compte gagnés par bonne réponse au quiz de fin, la première fois seulement.
    static let piecesParBonneReponse = 20
    static let savoirParBonneReponse = 15

    static let toutes: [Aventure] = {
        guard let url = Bundle.module.url(forResource: "aventures", withExtension: "json"),
              let data = try? Data(contentsOf: url),
              let liste = try? JSONDecoder().decode([Aventure].self, from: data) else { return [] }
        return liste.sorted { $0.ordre < $1.ordre }
    }()
}

extension Joueur {
    func aventureDebloquee(_ a: Aventure) -> Bool { victoires >= a.deblocage.victoires }
    func aventureLue(_ a: Aventure) -> Bool { aventuresLues.contains(a.id) }
    func quizFait(_ a: Aventure) -> Bool { aventuresQuiz[a.id] != nil }

    /// Chapitres ouverts mais pas encore lus (pastille « nouveau » sur l'accueil).
    var aventuresNouvelles: Int {
        Aventures.toutes.filter { aventureDebloquee($0) && !aventureLue($0) }.count
    }

    func marquerLue(_ a: Aventure) {
        if !aventuresLues.contains(a.id) { aventuresLues.append(a.id) }
    }

    /// Enregistre le score du quiz. La première fois, verse Pièces et Savoir ; renvoie le gain (0 ensuite).
    @discardableResult
    func terminerQuiz(_ a: Aventure, bonnes: Int) -> (pieces: Int, savoir: Int) {
        let premiere = aventuresQuiz[a.id] == nil
        aventuresQuiz[a.id] = max(aventuresQuiz[a.id] ?? 0, bonnes)
        marquerLue(a)
        guard premiere else { return (0, 0) }
        let gain = (bonnes * Aventures.piecesParBonneReponse, bonnes * Aventures.savoirParBonneReponse)
        pieces += gain.0
        gagnerXPCompte(gain.1)
        return gain
    }
}

/// Générateur pseudo-aléatoire déterministe (SplitMix64) : l'ordre des choix ne change pas d'un affichage à l'autre.
struct GenerateurStable: RandomNumberGenerator {
    private var etat: UInt64

    init(graine: String) {
        var h: UInt64 = 1469598103934665603
        for octet in graine.utf8 { h = (h ^ UInt64(octet)) &* 1099511628211 }
        etat = h
    }

    mutating func next() -> UInt64 {
        etat &+= 0x9E3779B97F4A7C15
        var z = etat
        z = (z ^ (z >> 30)) &* 0xBF58476D1CE4E5B9
        z = (z ^ (z >> 27)) &* 0x94D049BB133111EB
        return z ^ (z >> 31)
    }
}
