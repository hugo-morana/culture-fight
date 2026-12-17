import SwiftUI
import SwiftData
import UIKit

@main
struct CultureFightApp: App {
    init() { Charte.installer() }

    var body: some Scene {
        WindowGroup {
            ContentView()
                .preferredColorScheme(.dark)
        }
        .modelContainer(Sauvegarde.conteneur)
    }
}

struct ContentView: View {
    enum Ecran {
        case accueil
        case selection
        case collection
        case profil
        case boutique
        case carte
        case aventures
        case combat(CombatController)
    }

    @State private var ecran: Ecran = .accueil
    @State private var joueur: Joueur?
    /// Légendaires qui viennent de rejoindre la réserve (domaine complet), à annoncer.
    @State private var nouveauxLegendaires: [ModeleCombattant] = []
    /// Paquet de départ à ouvrir (nouveau joueur, premier lancement).
    @State private var paquetVisible = false
    /// Choix du combattant à entraîner, ouvert depuis l'accueil.
    @State private var choixEntrainement = false
    @AppStorage("paquetDepartOuvert") private var paquetDepartOuvert = false
    @Environment(\.modelContext) private var contexte
    @Environment(\.scenePhase) private var scenePhase

    var body: some View {
        Group {
            if let joueur {
                ecranCourant(joueur)
            } else {
                ProgressView()
            }
        }
        .onAppear {
            if joueur == nil { joueur = Sauvegarde.joueur(dans: contexte) }
            ServiceSons.partage.precharger()
            verifierLegendaires()
            if Sauvegarde.nouveauJoueur && !paquetDepartOuvert { paquetVisible = true }
        }
        .onChange(of: joueur?.reserve.count ?? 0) { _, _ in verifierLegendaires() }
        .sheet(isPresented: $choixEntrainement) {
            if let joueur { ChoixEntrainementView(modeles: joueur.modelesReserve) }
        }
        .fullScreenCover(isPresented: $paquetVisible) {
            PaquetDepartView(modeles: joueur?.modelesReserve ?? []) {
                paquetDepartOuvert = true
                paquetVisible = false
            }
        }
        .alert(titreLegendaire, isPresented: Binding(
            get: { !nouveauxLegendaires.isEmpty }, set: { if !$0 { nouveauxLegendaires = [] } })) {
            Button("Génial !") { nouveauxLegendaires = [] }
        } message: {
            Text(nouveauxLegendaires.map { m in
                if let domaines = Legendaires.domainesCroise(m.id) {
                    return "\(m.nom), Légendaire croisé (\(domaines.joined(separator: " + "))), rejoint ta réserve. Spécialité : \(m.specialite.nom.lowercased())."
                }
                return "\(m.nom), Légendaire du domaine \(m.specialite.domaine), rejoint ta réserve. Il pose des questions de tout le domaine."
            }
                .joined(separator: "\n"))
        }
        .onChange(of: scenePhase) { _, phase in
            if phase != .active { Sauvegarde.enregistrer(contexte) }
            ServiceAudio.partage.premierPlan(phase == .active)
        }
        .onChange(of: enCombat, initial: true) { _, combat in
            ServiceAudio.partage.entrer(combat ? .combat : .menus)
        }
        .onChange(of: nomEcran) { _, nouveau in
            // Navigation : clic en avant, son de retour vers l'accueil ; le combat a ses propres sons.
            switch nouveau {
            case "accueil": ServiceSons.partage.jouer(.retour)
            case "combat": break
            default: ServiceSons.partage.jouer(.tap)
            }
        }
    }

    private var titreLegendaire: String {
        if nouveauxLegendaires.allSatisfy({ Legendaires.domainesCroise($0.id) != nil }) { return "Légendaire croisé !" }
        return nouveauxLegendaires.count > 1 ? "Domaines complets !" : "Domaine complet !"
    }

    private func verifierLegendaires() {
        guard let joueur else { return }
        let arrives = joueur.attribuerLegendaires()
        if !arrives.isEmpty {
            Sauvegarde.enregistrer(contexte)
            nouveauxLegendaires = arrives
        }
    }

    private var nomEcran: String {
        switch ecran {
        case .accueil: return "accueil"
        case .selection: return "selection"
        case .collection: return "collection"
        case .profil: return "profil"
        case .boutique: return "boutique"
        case .carte: return "carte"
        case .aventures: return "aventures"
        case .combat: return "combat"
        }
    }

    /// Le thème de combat joue pendant le combat, le thème principal partout ailleurs.
    private var enCombat: Bool {
        if case .combat = ecran { return true }
        return false
    }

    /// Duel local à deux sur ce téléphone, avec les niveaux et tactiques de la réserve.
    private static func duel(_ equipes: [[ModeleCombattant]], noms: [String], joueur: Joueur) -> CombatController {
        CombatController(duel: equipes, noms: noms, profils: joueur.profils, niveaux: joueur.niveaux)
    }

    @ViewBuilder
    private func ecranCourant(_ joueur: Joueur) -> some View {
        switch ecran {
        case .accueil:
            AccueilView(pieces: joueur.pieces,
                        niveau: joueur.niveauCompte,
                        xp: joueur.xpCompte,
                        seuil: joueur.seuilNiveauSuivant,
                        prochainCoffre: Gains.prochainCoffre(apres: joueur.dernierCoffre),
                        ouvrirCoffre: { Sauvegarde.ouvrirCoffre(joueur, dans: contexte) },
                        combattre: { ecran = .selection },
                        collection: { ecran = .collection },
                        boutique: { ecran = .boutique },
                        profil: { ecran = .profil },
                        carte: { ecran = .carte },
                        aventures: { ecran = .aventures },
                        aventuresNouvelles: joueur.aventuresNouvelles,
                        chapitresLus: Aventures.toutes.filter { joueur.aventureLue($0) }.count,
                        chapitresTotal: Aventures.toutes.count,
                        entrainement: { choixEntrainement = true },
                        remettreAZero: {
                            self.joueur = Sauvegarde.remettreAZero(dans: contexte)
                            paquetDepartOuvert = false
                            paquetVisible = true
                        })
        case .collection:
            CollectionView(retour: { ecran = .accueil })
        case .profil:
            ProfilView(joueur: joueur, retour: { ecran = .accueil })
        case .carte:
            CarteCulturiaView(retour: { ecran = .accueil })
        case .aventures:
            AventuresView(joueur: joueur, retour: { ecran = .accueil })
        case .boutique:
            BoutiqueView(joueur: joueur, retour: { ecran = .accueil })
        case .selection:
            SelectionEquipeView(reserve: joueur.modelesReserve, niveaux: joueur.niveaux, retour: { ecran = .accueil },
                                lancerDuel: { equipe1, equipe2, noms in
                                    ecran = .combat(Self.duel([equipe1, equipe2], noms: noms, joueur: joueur))
                                }) { equipe, niveau in
                let ia = IAAdverse(niveau: niveau)
                let adverse = ia.choisirEquipe(parmi: Catalogue.prototype)
                ecran = .combat(CombatController(equipeJoueur: equipe, equipeIA: adverse, ia: ia,
                                                 profils: joueur.profils, niveaux: joueur.niveaux,
                                                 equipements: joueur.equipements, consommables: joueur.inventaire,
                                                 bonusPV: joueur.bonusPV))
            }
        case .combat(let controleur) where controleur.duel:
            // Duel local : rien n'est versé ni enregistré ; la revanche garde les équipes et les noms.
            CombatView(controleur: controleur,
                       rejouer: {
                           let camps = controleur.combat.camps
                           ecran = .combat(Self.duel(camps.map { $0.combattants.map(\.modele) },
                                                     noms: camps.map(\.nom), joueur: joueur))
                       },
                       accueil: { ecran = .accueil })
                .id(ObjectIdentifier(controleur))
        case .combat(let controleur):
            CombatView(controleur: controleur,
                       rejouer: { ecran = .selection },
                       accueil: { ecran = .accueil },
                       termine: { Sauvegarde.crediter(controleur, a: joueur, dans: contexte) },
                       abandonne: { Sauvegarde.abandon(controleur, de: joueur, dans: contexte) })
                .id(ObjectIdentifier(controleur))
        }
    }
}

// MARK: - Éléments communs

extension Specialite {
    /// Une couleur par domaine, celle de sa vignette (`IdentiteDomaine`).
    var couleur: Color { IdentiteDomaine.couleur(domaine) }
}

/// Illustrations des combattants (`Resources/combattant-<id>.jpg`), chargées une fois.
final class Illustrations: @unchecked Sendable {
    static let partage = Illustrations()
    private let cache = NSCache<NSString, UIImage>()

    /// Illustration du combattant, ou sa tenue alternative si le joueur la porte.
    func image(pour id: String) -> UIImage? {
        if Tenues.portee(id), let tenue = ressource("tenue-\(id)", type: "jpg") { return tenue }
        return ressource("combattant-\(id)", type: "jpg")
    }

    /// Une image des ressources de l'app (illustration, logo…), gardée en cache.
    func ressource(_ nom: String, type ext: String) -> UIImage? {
        let cle = "\(nom).\(ext)" as NSString
        if let image = cache.object(forKey: cle) { return image }
        let url = Bundle.module.url(forResource: nom, withExtension: ext)
            ?? Bundle.main.url(forResource: nom, withExtension: ext)
        guard let url, let data = try? Data(contentsOf: url), let image = UIImage(data: data) else { return nil }
        cache.setObject(image, forKey: cle)
        return image
    }
}

/// Portrait du combattant : son illustration, ou ses initiales s'il n'en a pas encore.
struct Avatar: View {
    let modele: ModeleCombattant
    var taille: CGFloat = 48

    var body: some View {
        if let image = Illustrations.partage.image(pour: modele.id) {
            Image(uiImage: image)
                .resizable()
                .scaledToFill()
                .frame(width: taille, height: taille, alignment: .top)
                .clipped()
                .clipShape(RoundedRectangle(cornerRadius: taille * 0.22))
                .overlay(RoundedRectangle(cornerRadius: taille * 0.22)
                    .stroke(modele.specialite.couleur, lineWidth: 2))
        } else {
            ZStack {
                Circle().fill(modele.specialite.couleur.gradient)
                Text(modele.initiales)
                    .font(.titre(taille * 0.36))
                    .foregroundStyle(.white)
            }
            .frame(width: taille, height: taille)
        }
    }
}

struct BarrePV: View {
    let pv: Int
    let pvMax: Int

    private var ratio: Double { pvMax > 0 ? Double(max(0, pv)) / Double(pvMax) : 0 }
    private var couleur: Color { ratio > 0.5 ? .green : (ratio > 0.25 ? .yellow : .red) }

    var body: some View {
        GeometryReader { geo in
            ZStack(alignment: .leading) {
                Capsule().fill(Color.white.opacity(0.12))
                Capsule().fill(couleur).frame(width: geo.size.width * ratio)
            }
        }
        .frame(height: 8)
        .animation(.easeOut(duration: 0.4), value: pv)
    }
}

/// Coffre gratuit de l'accueil : 20 à 60 Pièces toutes les 4 heures.
struct BoutonCoffre: View {
    let prochain: Date
    let ouvrir: () -> Int?

    @State private var gain: Int?
    @State private var envol = false

    var body: some View {
        TimelineView(.periodic(from: .now, by: 1)) { contexte in
            let pret = contexte.date >= prochain
            Button {
                guard let pieces = ouvrir() else { return }
                gain = pieces
                envol = false
                withAnimation(.easeOut(duration: 1.4)) { envol = true }
            } label: {
                HStack(spacing: 8) {
                    Image(systemName: pret ? "gift.fill" : "gift")
                        .symbolEffect(.pulse, isActive: pret)
                    Text(pret ? "Ouvrir le coffre gratuit" : "Coffre dans \(Self.attente(jusqua: prochain, depuis: contexte.date))")
                        .font(.nom(15, relativeTo: .subheadline))
                        .monospacedDigit()
                }
                .frame(maxWidth: .infinity)
            }
            .buttonStyle(.bordered)
            .tint(pret ? Charte.or : .gray)
            .disabled(!pret)
        }
        .overlay {
            if let gain {
                Text("+\(gain) Pièces")
                    .font(.titre(26))
                    .foregroundStyle(.yellow)
                    .shadow(color: .black.opacity(0.6), radius: 3)
                    .offset(y: envol ? -90 : 0)
                    .opacity(envol ? 0 : 1)
                    .scaleEffect(envol ? 1.4 : 0.8)
                    .allowsHitTesting(false)
            }
        }
        .sensoryFeedback(.success, trigger: gain)
        .onChange(of: gain) { _, nouveau in
            if nouveau != nil { ServiceSons.partage.jouer(.pieces) }
        }
    }

    /// « 3 h 05 min », « 12 min 40 s ».
    static func attente(jusqua fin: Date, depuis maintenant: Date) -> String {
        let reste = max(0, Int(fin.timeIntervalSince(maintenant)))
        let h = reste / 3600, m = (reste % 3600) / 60, s = reste % 60
        if h > 0 { return String(format: "%d h %02d min", h, m) }
        return String(format: "%d min %02d s", m, s)
    }
}
