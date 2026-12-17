import Foundation

/// Façon de répondre du défenseur, choisie après le temps de lecture (game design, validé le 17/12) :
/// Duo (2 choix), Carré (4 choix) ou Sans filet (réponse tapée, sans choix).
/// Valeurs dans profils.json (`modes`), fixées par outils/simulation.py.
enum ModeReponse: String, CaseIterable, Identifiable, Sendable, Codable {
    case duo
    case carre
    case sansFilet

    var id: String { rawValue }

    var nom: String {
        switch self {
        case .duo: return "Duo"
        case .carre: return "Carré"
        case .sansFilet: return "Sans filet"
        }
    }

    var icone: String {
        switch self {
        case .duo: return "square.split.2x1.fill"
        case .carre: return "square.grid.2x2.fill"
        case .sansFilet: return "keyboard.fill"
        }
    }

    /// Ce que le choix change, en une ligne.
    var detail: String {
        switch self {
        case .duo:
            return "2 choix · erreur ×\(Self.texte(multiplicateurErreur)), sans bonus de vitesse ni Inspiration"
        case .carre:
            return "4 choix · règles normales"
        case .sansFilet:
            return "Tu tapes la réponse · erreur ×\(Self.texte(multiplicateurErreur)), bonus de vitesse ×\(Self.texte(facteurVitesse)), Inspiration +\(gainJauge)"
        }
    }

    private var valeurs: ProfilStats.ValeursMode? { ProfilStats.fichier?.modes?[rawValue] }

    /// Multiplicateur des dégâts sur une mauvaise réponse.
    var multiplicateurErreur: Double {
        if let v = valeurs?.erreur { return v }
        switch self {
        case .duo: return 1.5
        case .carre: return 1
        case .sansFilet: return 0.75
        }
    }

    /// Cases de jauge d'Inspiration gagnées sur une bonne réponse (avant le bonus des Mages).
    var gainJauge: Int {
        if let v = valeurs?.jauge { return v }
        switch self {
        case .duo: return 0
        case .carre: return 1
        case .sansFilet: return 2
        }
    }

    /// Multiplicateur du bonus de vitesse de la famille (0 en Duo : aucun bonus).
    var facteurVitesse: Double {
        if let v = valeurs?.bonusVitesse { return v }
        switch self {
        case .duo: return 0
        case .carre: return 1
        case .sansFilet: return 2
        }
    }

    /// Secondes de chrono en plus pour taper la réponse.
    static let bonusTempsSansFilet: Double = 6
    /// Temps de choix du mode non compté dans la vitesse (au plus), et temps de frappe en Sans filet.
    static let tempsChoixOffert: Double = 1.5
    static let tempsFrappeOffert: Double = 3

    private static func texte(_ x: Double) -> String {
        x == x.rounded() ? String(Int(x)) : String(format: "%.2g", x).replacingOccurrences(of: ".", with: ",")
    }
}

/// Réponse tapée (Sans filet) : questions qui s'y prêtent et comparaison tolérante.
enum ReponseLibre {
    /// Débuts d'énoncé ou mots qui supposent de voir les choix (« Lequel de ces… », « Parmi… »).
    private static let enoncesExclus = [
        "lequel", "laquelle", "lesquel", "parmi", "ces ", "cette liste", "suivant", "suivante",
        "intrus", "n'est pas", "ne fait pas", "n'a pas", "ne sont pas", "vrai ou faux", "affirmation",
        "proposition", "dans l'ordre", "environ", "à peu près", "approximativement", "ci-dessous",
    ]
    private static let choixExclus: Set<String> = ["vrai", "faux", "oui", "non", "aucun", "aucune", "tous", "toutes"]
    private static let articles: Set<String> = ["le", "la", "les", "l", "un", "une", "des", "du", "de", "d", "the", "a", "an"]

    /// La question peut-elle se jouer Sans filet ? Réponse courte, énoncé qui ne renvoie pas aux choix,
    /// et aucune mauvaise réponse assez proche pour être acceptée par erreur.
    static func estPossible(_ q: Question) -> Bool {
        let bonne = q.texteBonneReponse.trimmingCharacters(in: .whitespaces)
        guard bonne.count <= 32, bonne.split(separator: " ").count <= 4,
              !bonne.contains("…"), !bonne.contains("..."), !bonne.lowercased().contains(" ou "),
              !bonne.contains(where: { "[]<>≤≥=;/^√∑∫".contains($0) }) else { return false }
        let enonce = q.enonce.lowercased()
        guard !enoncesExclus.contains(where: { enonce.contains($0) }) else { return false }
        let normalises = q.choix.map(normaliser)
        guard !normalises.contains(where: { choixExclus.contains($0) }) else { return false }
        let cible = normaliser(bonne)
        guard !cible.isEmpty else { return false }
        for (i, autre) in normalises.enumerated() where i != q.bonneReponse {
            if autre == cible || distance(autre, cible) <= tolerance(cible) { return false }
        }
        return true
    }

    /// La réponse tapée est-elle la bonne ? Sans tenir compte des majuscules, des accents, de la
    /// ponctuation ni d'un article au début ; une ou deux fautes de frappe acceptées selon la longueur,
    /// aucune sur un nombre. Pour un nom de personne, le nom de famille seul suffit.
    static func correspond(_ saisie: String, a q: Question) -> Bool {
        let tape = normaliser(saisie)
        guard !tape.isEmpty else { return false }
        let bonne = q.texteBonneReponse
        var cibles = [bonne]
        let sansParentheses = bonne.replacingOccurrences(of: "\\s*\\([^)]*\\)", with: "", options: .regularExpression)
        if sansParentheses != bonne { cibles.append(sansParentheses) }
        // La réponse tapée ne doit pas désigner une mauvaise réponse.
        let mauvaises = q.choix.indices.filter { $0 != q.bonneReponse }.map { normaliser(q.choix[$0]) }
        if mauvaises.contains(tape) { return false }
        let normalisees = cibles.map(normaliser).filter { !$0.isEmpty }
        if normalisees.contains(where: { tape == $0 || distance(tape, $0) <= tolerance($0) }) { return true }
        // La fin de la réponse suffit (nom de famille, « ATS-3 » pour « le satellite ATS-3 »),
        // si elle fait au moins 4 caractères et ne termine aucune mauvaise réponse.
        guard tape.count >= 4, !tape.allSatisfy(\.isNumber), !mauvaises.contains(where: { $0.hasSuffix(tape) }) else { return false }
        return normalisees.contains { $0.count > tape.count && $0.hasSuffix(tape) }
    }

    /// Minuscules sans accents, sans article au début, lettres et chiffres seulement.
    static func normaliser(_ texte: String) -> String {
        var t = texte.lowercased()
            .replacingOccurrences(of: "œ", with: "oe")
            .replacingOccurrences(of: "æ", with: "ae")
            .folding(options: [.diacriticInsensitive, .caseInsensitive], locale: Locale(identifier: "fr_FR"))
        t = t.replacingOccurrences(of: "’", with: "'")
        let mots = t.split(whereSeparator: { !$0.isLetter && !$0.isNumber }).map(String.init)
        var garde = mots
        if garde.count > 1, let premier = garde.first, articles.contains(premier) { garde.removeFirst() }
        return garde.joined()
    }

    /// Fautes de frappe acceptées : aucune sur un nombre ou un mot de 3 lettres, une jusqu'à 7, deux au-delà.
    static func tolerance(_ cible: String) -> Int {
        if cible.allSatisfy(\.isNumber) || cible.count <= 3 { return 0 }
        return cible.count <= 7 ? 1 : 2
    }

    /// Distance d'édition (Levenshtein).
    static func distance(_ a: String, _ b: String) -> Int {
        let x = Array(a), y = Array(b)
        if x.isEmpty { return y.count }
        if y.isEmpty { return x.count }
        var precedente = Array(0...y.count)
        var courante = [Int](repeating: 0, count: y.count + 1)
        for i in 1...x.count {
            courante[0] = i
            for j in 1...y.count {
                let cout = x[i - 1] == y[j - 1] ? 0 : 1
                courante[j] = min(precedente[j] + 1, courante[j - 1] + 1, precedente[j - 1] + cout)
            }
            swap(&precedente, &courante)
        }
        return precedente[y.count]
    }
}
