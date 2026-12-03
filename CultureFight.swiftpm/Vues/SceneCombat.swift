import SwiftUI
import UIKit

// MARK: - Une scène à jouer

/// Ce que la scène de combat met en images après une réponse : un coup qui touche, une esquive,
/// ou une esquive suivie d'un Contre des Arts martiaux.
struct SceneJouee: Identifiable {
    enum Issue {
        /// Mauvaise réponse : le coup touche le défenseur.
        case touche(degats: Int, absorbes: Int, ko: Bool)
        /// Bonne réponse : le défenseur esquive.
        case esquive
        /// Bonne réponse rapide d'un Arts martiaux : esquive, puis coup immédiat sur le questionneur.
        case contre(degats: Int)
    }

    let id: Int
    let attaquant: ModeleCombattant
    let defenseur: ModeleCombattant
    let nomAttaquant: String
    let nomDefenseur: String
    /// L'attaquant est le joueur (en bas à gauche) ; sinon il est en haut à droite.
    let attaquantEnBas: Bool
    let issue: Issue
    let vitesse: Vitesse
    /// PV avant et après le tour, pour faire descendre les barres à l'impact.
    let pvAttaquant: (avant: Int, apres: Int, max: Int)
    let pvDefenseur: (avant: Int, apres: Int, max: Int)

    /// Moment de l'impact du premier coup (secondes depuis le début de la scène).
    static let impact: Double = 0.85
    /// Retard du Contre sur l'impact du premier coup.
    static let retardContre: Double = 0.62

    /// Durée avant le fondu de sortie.
    var duree: Double {
        switch issue {
        case .touche(_, _, let ko): return Self.impact + (ko ? 1.6 : 1.15)
        case .esquive: return Self.impact + 1.0
        case .contre: return Self.impact + Self.retardContre + 1.1
        }
    }
}

extension FamilleStyle {
    /// Couleur des effets de la scène de combat (aura, étincelles, onde de choc).
    var couleurScene: Color {
        switch self {
        case .ombres: return Color(red: 0.62, green: 0.4, blue: 1)
        case .guerriersLourds: return Color(red: 1, green: 0.45, blue: 0.15)
        case .chevaliers: return Color(red: 1, green: 0.85, blue: 0.35)
        case .artsMartiaux: return Color(red: 0.35, green: 0.95, blue: 0.75)
        case .bretteurs: return Color(red: 0.85, green: 0.9, blue: 1)
        case .mages: return Color(red: 0.45, green: 0.6, blue: 1)
        case .creatures: return Color(red: 1, green: 0.3, blue: 0.1)
        case .mortsVivants: return Color(red: 0.55, green: 1, blue: 0.5)
        case .tireurs: return Color(red: 0.95, green: 0.75, blue: 0.4)
        case .soldats: return Color(red: 1, green: 0.6, blue: 0.3)
        }
    }
}

// MARK: - Courbes

private enum Courbe {
    static func borne(_ x: Double) -> Double { min(1, max(0, x)) }
    /// Avancement de 0 à 1 entre a et b.
    static func p(_ t: Double, _ a: Double, _ b: Double) -> Double { borne((t - a) / (b - a)) }
    static func sortie(_ x: Double) -> Double { 1 - pow(1 - x, 3) }
    static func entree(_ x: Double) -> Double { x * x * x }
    /// Sortie avec léger dépassement, pour les arrivées qui « claquent ».
    static func rebond(_ x: Double) -> Double {
        let c1 = 1.70158, c3 = c1 + 1
        return 1 + c3 * pow(x - 1, 3) + c1 * pow(x - 1, 2)
    }
}

// MARK: - La scène

/// Vue plein écran jouée après chaque réponse : les deux combattants en grand, l'attaquant prend son élan
/// et se rue sur le défenseur, qui encaisse (flash, onde de choc, étincelles, recul, dégâts, barre de PV)
/// ou esquive (images rémanentes) et, pour les Arts martiaux, contre aussitôt. Un toucher la passe.
struct SceneCombat: View {
    let scene: SceneJouee
    let fin: () -> Void

    /// Réglage « Scènes de combat » (profil), mémorisé sur l'appareil.
    static let cleReglage = "scenesCombat"

    @State private var debut = Date()
    @State private var finie = false

    private var T: Double { SceneJouee.impact }
    private var Tc: Double { SceneJouee.impact + SceneJouee.retardContre }

    private var estContre: Bool { if case .contre = scene.issue { return true } else { return false } }
    private var estEsquive: Bool {
        switch scene.issue {
        case .esquive, .contre: return true
        case .touche: return false
        }
    }

    var body: some View {
        TimelineView(.animation) { contexte in
            let t = contexte.date.timeIntervalSince(debut)
            GeometryReader { geo in
                contenu(t: t, taille: geo.size)
            }
        }
        .ignoresSafeArea()
        .contentShape(Rectangle())
        .onTapGesture { terminer() }
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(texteAccessible)
        .accessibilityAddTraits(.isButton)
        .accessibilityHint("Touchez pour passer")
        .task { await deroulerLesSons() }
    }

    // MARK: Mise en page

    private struct Placement {
        var att: CGPoint
        var def: CGPoint
        var attEchelle: CGFloat = 1
        var attAngle: Double = 0
        var defAngle: Double = 0
        var defOpacite: Double = 1
        var defGris: Double = 0
        var aura: Double = 0
    }

    private func contenu(t: Double, taille: CGSize) -> some View {
        let w: CGFloat = taille.width, h: CGFloat = taille.height
        let largeurPortrait: CGFloat = min(w * 0.42, 200)
        let tailleP = CGSize(width: largeurPortrait, height: largeurPortrait * 1.3)
        let haut = CGPoint(x: w * 0.7, y: h * 0.32)
        let bas = CGPoint(x: w * 0.3, y: h * 0.64)
        let att0 = scene.attaquantEnBas ? bas : haut
        let def0 = scene.attaquantEnBas ? haut : bas
        let place = placement(t: t, att0: att0, def0: def0, largeur: w)
        let fondu = Courbe.p(t, 0, 0.25) * (1 - Courbe.p(t, scene.duree, scene.duree + 0.25))
        let couleurAtt = scene.attaquant.familleStyle.couleurScene
        let couleurDef = scene.defenseur.familleStyle.couleurScene
        let secousse = secousseEcran(t: t)

        return ZStack {
            // Fond : nuit profonde, halo de l'attaquant, lignes de vitesse pendant la ruée.
            Color.black.opacity(0.92)
            RadialGradient(colors: [couleurAtt.opacity(0.35 + 0.25 * place.aura), .clear],
                           center: UnitPoint(x: att0.x / w, y: att0.y / h),
                           startRadius: 10, endRadius: max(w, h) * 0.7)
            LignesVitesse(t: t, intensite: intensiteVitesse(t: t),
                          direction: CGVector(dx: def0.x - att0.x, dy: def0.y - att0.y),
                          couleur: couleurAtt)
            // Sol en diagonale pour poser la scène.
            Path { p in
                p.move(to: CGPoint(x: 0, y: h * 0.86))
                p.addLine(to: CGPoint(x: w, y: h * 0.5))
            }
            .stroke(LinearGradient(colors: [.clear, Charte.or.opacity(0.35), .clear],
                                   startPoint: .leading, endPoint: .trailing), lineWidth: 1)

            bandeauHaut(t: t, w: w)
                .position(x: w / 2, y: h * 0.1)

            // Images rémanentes : esquive du défenseur, ruées.
            ForEach(1..<4, id: \.self) { k in
                let passe = placement(t: t - Double(k) * 0.04, att0: att0, def0: def0, largeur: w)
                let opacite = 0.32 / Double(k)
                portrait(scene.defenseur, taille: tailleP, teinte: couleurDef)
                    .colorMultiply(Color(red: 0.5, green: 0.75, blue: 1))
                    .opacity(opacite * visibiliteFantomeDefenseur(t: t))
                    .rotationEffect(.degrees(passe.defAngle))
                    .position(passe.def)
                portrait(scene.attaquant, taille: tailleP, teinte: couleurAtt)
                    .colorMultiply(couleurAtt)
                    .opacity(opacite * visibiliteFantomeAttaquant(t: t))
                    .scaleEffect(passe.attEchelle)
                    .rotationEffect(.degrees(passe.attAngle))
                    .position(passe.att)
            }

            // Le défenseur.
            combattant(scene.defenseur, nom: scene.nomDefenseur, taille: tailleP, teinte: couleurDef,
                       pv: pvAffiches(t: t, de: scene.pvDefenseur, impact: estEsquive ? nil : T),
                       rouge: rougeDefenseur(t: t), enBas: !scene.attaquantEnBas)
                .saturation(1 - place.defGris)
                .opacity(place.defOpacite)
                .rotationEffect(.degrees(place.defAngle))
                .position(place.def)
                .zIndex(1)

            // L'attaquant, devant pendant sa ruée.
            combattant(scene.attaquant, nom: scene.nomAttaquant, taille: tailleP, teinte: couleurAtt,
                       pv: pvAffiches(t: t, de: scene.pvAttaquant, impact: estContre ? Tc : nil),
                       rouge: rougeAttaquant(t: t), enBas: scene.attaquantEnBas)
                .shadow(color: couleurAtt.opacity(place.aura), radius: 8 + 26 * place.aura)
                .scaleEffect(place.attEchelle)
                .rotationEffect(.degrees(place.attAngle))
                .position(place.att)
                .zIndex(t >= 0.6 && t < T + 0.5 ? 2 : 0)

            // Impacts : onde de choc, gerbe d'étincelles, chiffre des dégâts.
            if case .touche(let degats, let absorbes, let ko) = scene.issue {
                ImpactScene(t: t - T, couleur: couleurAtt)
                    .position(placement(t: T, att0: att0, def0: def0, largeur: w).def)
                    .zIndex(3)
                ChiffreScene(t: t - T, texte: degats > 0 ? "−\(degats)" : (absorbes > 0 ? "Bloqué" : "0"),
                             couleur: degats > 0 ? .red : RoleCombat.defense.couleur)
                    .position(x: def0.x, y: def0.y - tailleP.height * 0.62)
                    .zIndex(4)
                if ko {
                    TamponScene(t: t - (T + 0.75), texte: "K.O. !", couleur: .red)
                        .position(def0)
                        .zIndex(5)
                }
            }
            if estEsquive {
                TamponScene(t: t - (T - 0.06), texte: "Esquive !", couleur: RoleCombat.defense.couleur,
                            sousTitre: scene.vitesse == .eclair ? "Éclair" : (scene.vitesse == .rapide ? "Rapide" : nil))
                    .position(x: def0.x, y: def0.y - tailleP.height * 0.66)
                    .zIndex(4)
            }
            if case .contre(let degats) = scene.issue {
                ImpactScene(t: t - Tc, couleur: couleurDef)
                    .position(placement(t: Tc, att0: att0, def0: def0, largeur: w).att)
                    .zIndex(3)
                TamponScene(t: t - Tc, texte: "Contre !", couleur: couleurDef)
                    .position(x: att0.x, y: att0.y + tailleP.height * 0.68)
                    .zIndex(4)
                ChiffreScene(t: t - Tc, texte: "−\(degats)", couleur: .red)
                    .position(x: att0.x, y: att0.y - tailleP.height * 0.62)
                    .zIndex(4)
            }

            // Flash blanc à l'impact.
            Color.white
                .opacity(flash(t: t))
                .blendMode(.plusLighter)
                .allowsHitTesting(false)
                .zIndex(6)

            Text("Touchez pour passer")
                .font(.caption2)
                .foregroundStyle(.white.opacity(0.45))
                .position(x: w / 2, y: h - 40)
        }
        .offset(secousse)
        .opacity(fondu)
    }

    // MARK: Mouvements

    private func placement(t: Double, att0: CGPoint, def0: CGPoint, largeur: CGFloat) -> Placement {
        let dx = def0.x - att0.x, dy = def0.y - att0.y
        let distance = max(1, sqrt(dx * dx + dy * dy))
        let dir = CGVector(dx: dx / distance, dy: dy / distance)
        let perp = CGVector(dx: -dir.dy, dy: dir.dx)

        // Entrée : chacun arrive de son côté de l'écran.
        let entree = Courbe.rebond(Courbe.p(t, 0, 0.42))
        let sensAtt: CGFloat = scene.attaquantEnBas ? -1 : 1
        let decalageAtt: CGFloat = sensAtt * largeur * CGFloat(1 - entree)
        let decalageDef: CGFloat = -sensAtt * largeur * CGFloat(1 - entree)

        // Attaquant : élan (recul), ruée, retour ; recul sous le Contre.
        let elan = Courbe.sortie(Courbe.p(t, 0.4, 0.62))
        let ruee = Courbe.entree(Courbe.p(t, 0.62, T))
        let retour = Courbe.sortie(Courbe.p(t, T + 0.12, T + 0.5))
        let portee = (estEsquive ? 0.86 : 0.6) * distance
        var a: Double
        if t < 0.62 { a = -24 * elan }
        else if t < T + 0.12 { a = -24 * (1 - ruee) + portee * ruee }
        else { a = portee * (1 - retour) }
        var attPerp = 0.0
        if estContre && t >= Tc {
            let k = Courbe.sortie(Courbe.p(t, Tc, Tc + 0.1)) * (1 - Courbe.sortie(Courbe.p(t, Tc + 0.25, Tc + 0.7)))
            a -= 36 * k
            attPerp = sin((t - Tc) * 55) * 6 * exp(-(t - Tc) * 7)
        }
        var place = Placement(
            att: CGPoint(x: att0.x + decalageAtt + dir.dx * a + perp.dx * attPerp,
                         y: att0.y + dir.dy * a + perp.dy * attPerp),
            def: CGPoint(x: def0.x + decalageDef, y: def0.y))
        place.attEchelle = 1 + 0.07 * elan * (1 - retour)
        place.attAngle = (scene.attaquantEnBas ? 1 : -1) * 8 * ruee * (1 - retour)
        place.aura = t < T ? elan : max(0, 1 - Courbe.p(t, T, T + 0.4))

        // Défenseur.
        switch scene.issue {
        case .touche(_, _, let ko):
            let recul = Courbe.sortie(Courbe.p(t, T, T + 0.1)) * (1 - Courbe.sortie(Courbe.p(t, T + 0.25, T + 0.75)))
            let tremble = t >= T ? sin((t - T) * 60) * 7 * exp(-(t - T) * 7) : 0
            place.def.x += dir.dx * 42 * recul + perp.dx * tremble
            place.def.y += dir.dy * 42 * recul + perp.dy * tremble
            place.defAngle = (scene.attaquantEnBas ? 1 : -1) * 10 * recul
            if ko {
                let chute = Courbe.entree(Courbe.p(t, T + 0.6, T + 1.05))
                place.defAngle += (scene.attaquantEnBas ? 1 : -1) * 72 * chute
                place.def.y += 50 * chute
                place.defOpacite = 1 - 0.6 * chute
                place.defGris = Courbe.p(t, T + 0.3, T + 0.8)
            }
        case .esquive, .contre:
            let pas = Courbe.sortie(Courbe.p(t, T - 0.14, T + 0.02))
            let revient = Courbe.sortie(Courbe.p(t, T + 0.42, T + 0.75))
            var cote = 74 * pas * (1 - revient)
            var avance = 0.0
            if estContre {
                // Depuis son pas de côté, il fond sur l'attaquant revenu à sa place, puis rentre.
                let fond = Courbe.entree(Courbe.p(t, T + 0.42, Tc))
                let rentre = Courbe.sortie(Courbe.p(t, Tc + 0.12, Tc + 0.5))
                cote = 74 * pas * (1 - fond)
                avance = 0.62 * distance * fond * (1 - rentre)
            }
            place.def.x += perp.dx * cote - dir.dx * avance
            place.def.y += perp.dy * cote - dir.dy * avance
            place.defAngle = (scene.attaquantEnBas ? -1 : 1) * 14 * pas * (1 - revient)
        }
        return place
    }

    private func visibiliteFantomeDefenseur(t: Double) -> Double {
        guard estEsquive else { return 0 }
        let esquive = t > T - 0.16 && t < T + 0.2
        let charge = estContre && t > T + 0.4 && t < Tc + 0.1
        return esquive || charge ? 1 : 0
    }

    private func visibiliteFantomeAttaquant(t: Double) -> Double {
        t > 0.62 && t < T + 0.08 ? 1 : 0
    }

    private func intensiteVitesse(t: Double) -> Double {
        let ruee = Courbe.p(t, 0.5, 0.7) * (1 - Courbe.p(t, T + 0.05, T + 0.45))
        let contre = estContre ? Courbe.p(t, T + 0.4, Tc - 0.05) * (1 - Courbe.p(t, Tc, Tc + 0.35)) : 0
        return max(ruee, contre)
    }

    private func flash(t: Double) -> Double {
        var f = 0.0
        if !estEsquive, t >= T { f = 0.75 * (1 - Courbe.p(t, T, T + 0.2)) }
        if estContre, t >= Tc { f = max(f, 0.6 * (1 - Courbe.p(t, Tc, Tc + 0.2))) }
        if estEsquive, t >= T - 0.04 { f = max(f, 0.18 * (1 - Courbe.p(t, T - 0.04, T + 0.12))) }
        return f
    }

    private func secousseEcran(t: Double) -> CGSize {
        var force = 0.0, depuis = 0.0
        if !estEsquive, t >= T { force = Double(scene.attaquant.familleStyle.secousse); depuis = T }
        if estContre, t >= Tc { force = 8; depuis = Tc }
        guard force > 0 else { return .zero }
        let e = t - depuis
        let amorti = exp(-e * 9)
        return CGSize(width: sin(e * 70) * force * amorti, height: cos(e * 55) * force * 0.6 * amorti)
    }

    private func rougeDefenseur(t: Double) -> Double {
        guard !estEsquive, t >= T else { return 0 }
        return 0.6 * (1 - Courbe.p(t, T, T + 0.45))
    }

    private func rougeAttaquant(t: Double) -> Double {
        guard estContre, t >= Tc else { return 0 }
        return 0.6 * (1 - Courbe.p(t, Tc, Tc + 0.45))
    }

    private func pvAffiches(t: Double, de pv: (avant: Int, apres: Int, max: Int), impact: Double?) -> (Double, Int) {
        guard let impact, pv.avant != pv.apres else { return (Double(max(0, pv.apres)), pv.max) }
        let p = Courbe.sortie(Courbe.p(t, impact, impact + 0.55))
        let valeur = Double(pv.avant) + Double(pv.apres - pv.avant) * p
        return (max(0, valeur), pv.max)
    }

    // MARK: Éléments

    private func portrait(_ modele: ModeleCombattant, taille: CGSize, teinte: Color) -> some View {
        Color.clear
            .frame(width: taille.width, height: taille.height)
            .overlay(alignment: .top) { IllustrationCombattant(modele: modele, taille: 54) }
            .clipShape(RoundedRectangle(cornerRadius: 20))
            .overlay(RoundedRectangle(cornerRadius: 20).stroke(teinte, lineWidth: 3))
    }

    private func combattant(_ modele: ModeleCombattant, nom: String, taille: CGSize, teinte: Color,
                            pv: (Double, Int), rouge: Double, enBas: Bool) -> some View {
        VStack(spacing: 6) {
            portrait(modele, taille: taille, teinte: teinte)
                .overlay(RoundedRectangle(cornerRadius: 20).fill(Color.red.opacity(rouge)).allowsHitTesting(false))
                .shadow(color: .black.opacity(0.6), radius: 10, y: 6)
            VStack(spacing: 3) {
                Text(nom)
                    .font(.titre(14, relativeTo: .caption))
                    .foregroundStyle(Charte.ivoire)
                    .lineLimit(1)
                    .minimumScaleFactor(0.6)
                BarrePVScene(valeur: pv.0, max: pv.1, enBas: enBas)
                    .frame(width: taille.width * 0.9)
            }
        }
    }

    private func bandeauHaut(t: Double, w: CGFloat) -> some View {
        let p = Courbe.rebond(Courbe.p(t, 0.1, 0.45))
        return HStack(spacing: 8) {
            Image(systemName: "bolt.fill")
                .foregroundStyle(RoleCombat.attaque.couleur)
            Text("\(scene.nomAttaquant) attaque")
                .font(.titre(18, relativeTo: .headline))
                .foregroundStyle(Charte.ivoire)
                .lineLimit(1)
                .minimumScaleFactor(0.6)
        }
        .padding(.horizontal, 16)
        .padding(.vertical, 8)
        .background(.black.opacity(0.5), in: Capsule())
        .overlay(Capsule().stroke(Charte.or.opacity(0.5), lineWidth: 1))
        .frame(maxWidth: w * 0.85)
        .scaleEffect(0.7 + 0.3 * p)
        .opacity(Courbe.p(t, 0.1, 0.3))
    }

    private var texteAccessible: String {
        switch scene.issue {
        case .touche(let degats, _, let ko):
            return "\(scene.nomAttaquant) touche \(scene.nomDefenseur) : \(degats) PV perdus" + (ko ? ", K.O." : "")
        case .esquive:
            return "\(scene.nomDefenseur) esquive l'attaque de \(scene.nomAttaquant)"
        case .contre(let degats):
            return "\(scene.nomDefenseur) esquive et contre : \(scene.nomAttaquant) perd \(degats) PV"
        }
    }

    // MARK: Sons et fin

    /// Sons calés sur l'image : le son d'attaque arrive à l'impact (`TempsAttaque.arrivee` après son début).
    @MainActor
    private func deroulerLesSons() async {
        let sons = ServiceSons.partage
        let impactLourd = UIImpactFeedbackGenerator(style: .heavy)
        impactLourd.prepare()
        func attendreJusqua(_ instant: Double) async -> Bool {
            let reste = instant - Date().timeIntervalSince(debut)
            if reste > 0 { try? await Task.sleep(for: .seconds(reste)) }
            return !Task.isCancelled && !finie
        }
        guard await attendreJusqua(T - TempsAttaque.arrivee) else { return }
        sons.jouer(.attaque(scene.attaquant.familleStyle))
        if estEsquive {
            guard await attendreJusqua(T - 0.08) else { return }
            sons.jouer(.esquive)
            UIImpactFeedbackGenerator(style: .light).impactOccurred()
        } else {
            guard await attendreJusqua(T) else { return }
            impactLourd.impactOccurred()
        }
        if case .touche(_, _, true) = scene.issue {
            guard await attendreJusqua(T + 0.7) else { return }
            sons.jouer(.ko)
        }
        if estContre {
            guard await attendreJusqua(Tc - TempsAttaque.arrivee) else { return }
            sons.jouer(.attaque(scene.defenseur.familleStyle))
            guard await attendreJusqua(Tc) else { return }
            impactLourd.impactOccurred()
        }
        guard await attendreJusqua(scene.duree + 0.25) else { return }
        terminer()
    }

    private func terminer() {
        guard !finie else { return }
        finie = true
        fin()
    }
}

// MARK: - Pièces de la scène

/// Barre de PV de la scène : verte, jaune puis rouge, avec le chiffre.
private struct BarrePVScene: View {
    let valeur: Double
    let max: Int
    let enBas: Bool

    var body: some View {
        let ratio = max > 0 ? Swift.max(0, Swift.min(1, valeur / Double(max))) : 0
        let couleur: Color = ratio > 0.5 ? .green : (ratio > 0.25 ? .yellow : .red)
        VStack(spacing: 2) {
            GeometryReader { geo in
                ZStack(alignment: .leading) {
                    Capsule().fill(.white.opacity(0.15))
                    Capsule().fill(couleur.gradient)
                        .frame(width: geo.size.width * ratio)
                }
            }
            .frame(height: 8)
            Text("\(Int(valeur.rounded())) / \(max) PV")
                .font(.caption2.monospacedDigit().bold())
                .foregroundStyle(.white.opacity(0.85))
        }
    }
}

/// Lignes de vitesse en diagonale, dans le sens de la ruée.
private struct LignesVitesse: View {
    let t: Double
    let intensite: Double
    let direction: CGVector
    let couleur: Color

    var body: some View {
        Canvas { ctx, taille in
            guard intensite > 0.01 else { return }
            let n = max(1, sqrt(direction.dx * direction.dx + direction.dy * direction.dy))
            let d = CGVector(dx: direction.dx / n, dy: direction.dy / n)
            for i in 0..<26 {
                let graine = Double(i) * 37.13
                let largeur = Double(taille.width), hauteur = Double(taille.height)
                let x: Double = (sin(graine) * 0.5 + 0.5) * largeur
                let y: Double = (cos(graine * 1.7) * 0.5 + 0.5) * hauteur
                let longueur: Double = 60 + 90 * (sin(graine * 3.1) * 0.5 + 0.5)
                let defile: Double = (t * 1400 + graine * 20).truncatingRemainder(dividingBy: largeur + hauteur)
                let cx: Double = x + Double(d.dx) * defile
                let cy: Double = y + Double(d.dy) * defile
                let px: Double = cx.truncatingRemainder(dividingBy: largeur + 200) - 100
                let py: Double = cy.truncatingRemainder(dividingBy: hauteur + 200) - 100
                var p = Path()
                p.move(to: CGPoint(x: px, y: py))
                p.addLine(to: CGPoint(x: px - d.dx * longueur, y: py - d.dy * longueur))
                ctx.stroke(p, with: .color((i % 3 == 0 ? couleur : .white).opacity(0.35 * intensite)), lineWidth: i % 4 == 0 ? 2 : 1)
            }
        }
        .allowsHitTesting(false)
    }
}

/// Impact : onde de choc, rayons et étincelles qui retombent, dans la couleur de la famille.
private struct ImpactScene: View {
    /// Temps depuis l'impact (négatif avant).
    let t: Double
    let couleur: Color

    var body: some View {
        Canvas { ctx, taille in
            Self.dessiner(dans: &ctx, taille: taille, t: t, couleur: couleur)
        }
        .frame(width: 420, height: 420)
        .blendMode(.plusLighter)
        .allowsHitTesting(false)
    }
}

extension ImpactScene {
    static func dessiner(dans ctx: inout GraphicsContext, taille: CGSize, t: Double, couleur: Color) {
        guard t >= 0, t < 0.9 else { return }
        let cx: Double = Double(taille.width) / 2
        let cy: Double = Double(taille.height) / 2
        let p: Double = Courbe.sortie(Courbe.p(t, 0, 0.5))
        // Onde de choc.
        let retards: [Double] = [0, 0.08]
        for i in 0..<retards.count {
            let q: Double = Courbe.sortie(Courbe.p(t, retards[i], retards[i] + 0.5))
            let r: Double = 20 + 150 * q
            let cadre = CGRect(x: cx - r, y: cy - r * 0.8, width: 2 * r, height: 1.6 * r)
            let teinte: Color = i == 0 ? couleur : .white
            let epaisseur: Double = 6 * (1 - q) + 1
            ctx.stroke(Path(ellipseIn: cadre), with: .color(teinte.opacity(0.9 * (1 - q))), lineWidth: CGFloat(epaisseur))
        }
        // Rayons.
        let opaciteRayons: Double = 1 - Courbe.p(t, 0.05, 0.45)
        for i in 0..<14 {
            let angle: Double = Double(i) / 14 * 2 * Double.pi + 0.3
            let debut: Double = 18 + 40 * p
            let fin: Double = debut + 30 + 70 * p
            var rayon = Path()
            rayon.move(to: CGPoint(x: cx + cos(angle) * debut, y: cy + sin(angle) * debut))
            rayon.addLine(to: CGPoint(x: cx + cos(angle) * fin, y: cy + sin(angle) * fin))
            let epaisseur: CGFloat = i % 2 == 0 ? 4 : 2
            ctx.stroke(rayon, with: .color(couleur.opacity(opaciteRayons)), lineWidth: epaisseur)
        }
        // Étincelles qui retombent.
        let opaciteEtincelles: Double = 1 - Courbe.p(t, 0.3, 0.85)
        let rayonEtincelle: Double = 3.5 * (1 - Courbe.p(t, 0.2, 0.85))
        for i in 0..<22 {
            let graine: Double = Double(i) * 12.9898
            let angle: Double = (sin(graine) * 0.5 + 0.5) * 2 * Double.pi
            let vitesse: Double = 160 + 220 * (cos(graine * 1.3) * 0.5 + 0.5)
            let x: Double = cx + cos(angle) * vitesse * t
            let y: Double = cy + sin(angle) * vitesse * t + 380 * t * t
            let cadre = CGRect(x: x - rayonEtincelle, y: y - rayonEtincelle,
                               width: 2 * rayonEtincelle, height: 2 * rayonEtincelle)
            let teinte: Color = i % 3 == 0 ? .white : couleur
            ctx.fill(Path(ellipseIn: cadre), with: .color(teinte.opacity(opaciteEtincelles)))
        }
    }
}

/// Chiffre des dégâts qui jaillit puis s'envole.
private struct ChiffreScene: View {
    let t: Double
    let texte: String
    let couleur: Color

    var body: some View {
        let apparition = Courbe.rebond(Courbe.p(t, 0, 0.25))
        Text(texte)
            .font(.titre(40, relativeTo: .largeTitle))
            .foregroundStyle(couleur)
            .shadow(color: .black, radius: 0, x: 2, y: 2)
            .shadow(color: couleur.opacity(0.8), radius: 12)
            .fixedSize()
            .scaleEffect(t < 0 ? 0.01 : 0.4 + 0.6 * apparition)
            .offset(y: -36 * Courbe.sortie(Courbe.p(t, 0.1, 1.1)))
            .opacity(t < 0 ? 0 : 1 - Courbe.p(t, 0.85, 1.15))
            .allowsHitTesting(false)
    }
}

/// Mot qui s'abat sur l'écran (« Esquive ! », « Contre ! », « K.O. ! »).
private struct TamponScene: View {
    let t: Double
    let texte: String
    let couleur: Color
    var sousTitre: String? = nil

    var body: some View {
        let p = Courbe.rebond(Courbe.p(t, 0, 0.22))
        VStack(spacing: 0) {
            if let sousTitre {
                Label(sousTitre, systemImage: "bolt.fill")
                    .font(.caption.bold())
                    .textCase(.uppercase)
                    .foregroundStyle(.yellow)
            }
            Text(texte)
                .font(.titre(34, relativeTo: .largeTitle))
                .foregroundStyle(couleur)
                .shadow(color: .black, radius: 0, x: 2, y: 2)
                .shadow(color: couleur.opacity(0.9), radius: 14)
        }
        .fixedSize()
        .rotationEffect(.degrees(-6))
        .scaleEffect(t < 0 ? 2.4 : 2.4 - 1.4 * p)
        .opacity(t < 0 ? 0 : Courbe.p(t, 0, 0.08) * (1 - Courbe.p(t, 0.9, 1.15)))
        .allowsHitTesting(false)
    }
}
