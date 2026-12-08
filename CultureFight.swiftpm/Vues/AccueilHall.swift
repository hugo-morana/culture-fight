import SwiftUI

// MARK: - Accueil : le Grand Hall du Savoir

/// Écran principal : le Grand Hall du Savoir. Une illustration de hall (bibliothèques, grande arche
/// ouverte sur un château) sert de décor ; la grande arche devient le portail « Combattre », les
/// bibliothèques de part et d'autre portent les arches Entraînement, Boutique, Collection et Carte,
/// le sol accueille les Aventures et le coffre, et un dock en bas reprend les destinations.
/// Animations : entrée en cascade, portail qui tourbillonne, rayons de lumière, poussière dorée,
/// lanternes qui vacillent, bannières des domaines qui se balancent, reflets sur le logo et les boutons.
struct AccueilView: View {
    let pieces: Int
    let niveau: Int
    let xp: Int
    let seuil: Int
    let prochainCoffre: Date
    let ouvrirCoffre: () -> Int?
    let combattre: () -> Void
    let collection: () -> Void
    let boutique: () -> Void
    let profil: () -> Void
    let carte: () -> Void
    /// Aventures de Culturia (tâche 149) et nombre de chapitres ouverts pas encore lus.
    var aventures: () -> Void = {}
    var aventuresNouvelles: Int = 0
    var chapitresLus: Int = 0
    var chapitresTotal: Int = 0
    /// Entraînement en solo : choix d'un combattant possédé.
    var entrainement: () -> Void = {}
    /// Bouton caché des testeurs (appui long de 3 s sur la ligne de copyright).
    var remettreAZero: () -> Void = {}

    @State private var apparu = false
    @State private var mentionsOuvertes = false
    @State private var confirmerRemiseAZero = false
    @Environment(\.accessibilityReduceMotion) private var reduit

    var body: some View {
        GeometryReader { geo in
            let plan = PlanHall(taille: geo.size, haut: geo.safeAreaInsets.top, bas: geo.safeAreaInsets.bottom)
            ZStack(alignment: .topLeading) {
                DecorHall(plan: plan, apparu: apparu, reduit: reduit)
                haut(plan)
                centre(plan)
                bas(plan)
            }
            .frame(width: geo.size.width, height: plan.hauteurTotale, alignment: .topLeading)
            .offset(y: -geo.safeAreaInsets.top)
        }
        .background(Charte.marine.ignoresSafeArea())
        .onAppear { apparu = true }
        .sheet(isPresented: $mentionsOuvertes) {
            NavigationStack {
                MentionsLegalesView()
                    .toolbar {
                        ToolbarItem(placement: .confirmationAction) {
                            Button("OK") { mentionsOuvertes = false }
                        }
                    }
            }
        }
        .confirmationDialog("Remettre la sauvegarde à zéro ?", isPresented: $confirmerRemiseAZero,
                            titleVisibility: .visible) {
            Button("Tout effacer et recommencer", role: .destructive, action: remettreAZero)
            Button("Annuler", role: .cancel) {}
        } message: {
            Text("Réservé aux testeurs : Pièces, combattants, parties et réglages de jeu seront effacés. Un nouveau paquet de départ sera tiré.")
        }
    }

    // MARK: Haut : jauge, Pièces, logo et bannières

    private func haut(_ plan: PlanHall) -> some View {
        VStack(spacing: 6) {
            HStack(alignment: .center, spacing: 8) {
                Button(action: profil) {
                    JaugeHall(niveau: niveau, xp: xp, seuil: seuil)
                }
                .buttonStyle(BoutonPresse())
                .accessibilityHint("Ouvre le profil et les statistiques")
                Spacer(minLength: 4)
                Button(action: boutique) {
                    CompteurPieces(pieces: pieces, reduit: reduit)
                }
                .buttonStyle(BoutonPresse())
                .accessibilityHint("Ouvre la boutique")
            }
            .offset(y: apparu ? 0 : -80)
            .opacity(apparu ? 1 : 0)
            .animation(.spring(duration: 0.7, bounce: 0.35).delay(0.15), value: apparu)
            HStack(spacing: 0) {
                BannieresDomaines(domaines: ["Histoire", "Vivant"], apparu: apparu, reduit: reduit, decalage: 0)
                LogoHall(apparu: apparu, reduit: reduit)
                    .frame(maxWidth: .infinity)
                BannieresDomaines(domaines: ["Univers", "Arts"], apparu: apparu, reduit: reduit, decalage: 2)
            }
            .frame(maxHeight: .infinity)
        }
        .padding(.horizontal, 14)
        .padding(.top, plan.haut + 4)
        .frame(width: plan.taille.width, height: max(120, plan.arche.minY - 10), alignment: .top)
    }

    // MARK: Centre : le portail et les quatre arches

    private func centre(_ plan: PlanHall) -> some View {
        let gauche = plan.colonneGauche, droite = plan.colonneDroite
        let largeur = min(gauche.width, droite.width) - 14
        let hauteur = (plan.arche.height - 12) / 2
        return ZStack(alignment: .topLeading) {
            PortailCombat(apparu: apparu, reduit: reduit, action: combattre)
                .frame(width: plan.arche.width, height: plan.arche.height)
                .position(x: plan.arche.midX, y: plan.arche.midY)
            tuile(.entrainement, x: gauche.midX, y: plan.arche.minY + hauteur / 2, largeur, hauteur, depuis: -1, rang: 0)
            tuile(.boutique, x: gauche.midX, y: plan.arche.maxY - hauteur / 2, largeur, hauteur, depuis: -1, rang: 1)
            tuile(.collection, x: droite.midX, y: plan.arche.minY + hauteur / 2, largeur, hauteur, depuis: 1, rang: 0)
            tuile(.carte, x: droite.midX, y: plan.arche.maxY - hauteur / 2, largeur, hauteur, depuis: 1, rang: 1)
        }
    }

    private func tuile(_ porte: PorteHall, x: CGFloat, y: CGFloat, _ largeur: CGFloat, _ hauteur: CGFloat,
                       depuis cote: CGFloat, rang: Int) -> some View {
        ArcheHall(porte: porte, reduit: reduit, action: action(porte))
            .frame(width: largeur, height: hauteur)
            .position(x: x, y: y)
            .offset(x: apparu ? 0 : cote * 220)
            .rotation3DEffect(.degrees(apparu ? 0 : Double(cote) * 70), axis: (0, 1, 0))
            .opacity(apparu ? 1 : 0)
            .animation(.spring(duration: 0.8, bounce: 0.3).delay(0.45 + Double(rang) * 0.12), value: apparu)
    }

    private func action(_ porte: PorteHall) -> () -> Void {
        switch porte {
        case .entrainement: return entrainement
        case .boutique: return boutique
        case .collection: return collection
        case .carte: return carte
        }
    }

    // MARK: Bas : Aventures, coffre, copyright et dock

    private func bas(_ plan: PlanHall) -> some View {
        VStack(spacing: 8) {
            Spacer(minLength: 0)
            HStack(spacing: 10) {
                CarteAventures(lus: chapitresLus, total: chapitresTotal, nouveaux: aventuresNouvelles,
                               reduit: reduit, action: aventures)
                CoffreHall(prochain: prochainCoffre, ouvrir: ouvrirCoffre, reduit: reduit)
                    .frame(width: min(130, plan.taille.width * 0.32))
            }
            .frame(height: 78)
            .offset(y: apparu ? 0 : 140)
            .opacity(apparu ? 1 : 0)
            .animation(.spring(duration: 0.8, bounce: 0.3).delay(0.75), value: apparu)
            Button { mentionsOuvertes = true } label: {
                Text("© \(MentionsLegalesView.annees) Hugo Morana · \(Catalogue.prototype.count) combattants")
                    .font(.caption2)
                    .foregroundStyle(Charte.ivoire.opacity(0.55))
            }
            .buttonStyle(.plain)
            .simultaneousGesture(LongPressGesture(minimumDuration: 3).onEnded { _ in confirmerRemiseAZero = true })
            .accessibilityHint("Ouvre les mentions légales et crédits")
            .opacity(apparu ? 1 : 0)
            .animation(.easeOut(duration: 0.6).delay(0.9), value: apparu)
            DockHall(combattre: combattre, entrainement: entrainement, collection: collection,
                     carte: carte, profil: profil)
                .offset(y: apparu ? 0 : 120)
                .animation(.spring(duration: 0.7, bounce: 0.3).delay(0.6), value: apparu)
        }
        .padding(.horizontal, 12)
        .padding(.bottom, max(plan.bas, 8))
        .frame(width: plan.taille.width, height: plan.hauteurTotale - plan.arche.maxY - 6)
        .offset(y: plan.arche.maxY + 6)
    }
}

// MARK: - Plan du hall

/// Place les éléments de l'écran sur l'illustration du hall (864 × 1536), affichée en remplissage :
/// la grande arche de l'image devient le portail, les bibliothèques de part et d'autre les colonnes.
struct PlanHall {
    let taille: CGSize
    let haut: CGFloat
    let bas: CGFloat

    static let image = CGSize(width: 864, height: 1536)
    /// Ouverture de la grande arche dans l'image.
    static let ouverture = CGRect(x: 300, y: 532, width: 240, height: 470)

    var hauteurTotale: CGFloat { taille.height + haut + bas }
    var echelle: CGFloat { max(taille.width / Self.image.width, hauteurTotale / Self.image.height) }
    var origine: CGPoint {
        CGPoint(x: (taille.width - Self.image.width * echelle) / 2,
                y: (hauteurTotale - Self.image.height * echelle) / 2)
    }

    /// Point de l'écran correspondant à un point de l'image.
    func point(_ x: CGFloat, _ y: CGFloat) -> CGPoint {
        CGPoint(x: origine.x + x * echelle, y: origine.y + y * echelle)
    }

    var arche: CGRect {
        let o = point(Self.ouverture.minX, Self.ouverture.minY)
        return CGRect(x: o.x, y: o.y, width: Self.ouverture.width * echelle, height: Self.ouverture.height * echelle)
    }

    var colonneGauche: CGRect { CGRect(x: 0, y: arche.minY, width: arche.minX - 4, height: arche.height) }
    var colonneDroite: CGRect {
        CGRect(x: arche.maxX + 4, y: arche.minY, width: taille.width - arche.maxX - 4, height: arche.height)
    }
}

// MARK: - Décor animé

/// L'illustration du hall et sa vie : lumière du portail, rayons, lanternes, poussière dorée,
/// rosace du sol qui tourne lentement.
struct DecorHall: View {
    let plan: PlanHall
    let apparu: Bool
    let reduit: Bool

    var body: some View {
        ZStack(alignment: .topLeading) {
            if let image = Illustrations.partage.ressource("accueil-hall", type: "jpg") {
                Image(uiImage: image)
                    .resizable()
                    .frame(width: PlanHall.image.width * plan.echelle, height: PlanHall.image.height * plan.echelle)
                    .offset(x: plan.origine.x, y: plan.origine.y)
            } else {
                FondAnime()
            }
            // Assombrit le haut et le bas pour la lisibilité.
            LinearGradient(stops: [.init(color: .black.opacity(0.55), location: 0),
                                   .init(color: .clear, location: 0.22),
                                   .init(color: .clear, location: 0.62),
                                   .init(color: Charte.marine.opacity(0.85), location: 1)],
                           startPoint: .top, endPoint: .bottom)
            if !reduit {
                RayonsPortail()
                    .frame(width: plan.arche.width * 3.2, height: plan.arche.width * 3.2)
                    .position(x: plan.arche.midX, y: plan.arche.minY + plan.arche.height * 0.38)
                    .opacity(apparu ? 1 : 0)
                    .animation(.easeIn(duration: 1.6).delay(0.5), value: apparu)
                RosaceSol()
                    .frame(width: 800 * plan.echelle, height: 800 * plan.echelle)
                    .scaleEffect(x: 1, y: 0.3)
                    .position(plan.point(430, 1190))
                Lanterne()
                    .frame(width: 90 * plan.echelle * 1.6, height: 90 * plan.echelle * 1.6)
                    .position(plan.point(22, 668))
                Lanterne(phase: 1.3)
                    .frame(width: 90 * plan.echelle * 1.6, height: 90 * plan.echelle * 1.6)
                    .position(plan.point(832, 665))
                Lanterne(phase: 0.6, intensite: 0.6)
                    .frame(width: 60 * plan.echelle * 1.6, height: 60 * plan.echelle * 1.6)
                    .position(plan.point(205, 297))
                Lanterne(phase: 2.1, intensite: 0.6)
                    .frame(width: 60 * plan.echelle * 1.6, height: 60 * plan.echelle * 1.6)
                    .position(plan.point(640, 300))
                PoussiereDoree()
                    .allowsHitTesting(false)
            }
        }
        .frame(width: plan.taille.width, height: plan.hauteurTotale, alignment: .topLeading)
        .clipped()
        .scaleEffect(apparu || reduit ? 1 : 1.18)
        .opacity(apparu ? 1 : 0)
        .animation(.easeOut(duration: 1.4), value: apparu)
        .allowsHitTesting(false)
        .accessibilityHidden(true)
    }
}

/// Rayons de lumière qui tournent lentement derrière le portail.
struct RayonsPortail: View {
    var body: some View {
        TimelineView(.animation) { contexte in
            let t = contexte.date.timeIntervalSinceReferenceDate
            ZStack {
                AngularGradient(colors: Self.rayons, center: .center)
                    .rotationEffect(.degrees(t * 6))
                AngularGradient(colors: Self.rayons, center: .center)
                    .rotationEffect(.degrees(-t * 4 + 15))
                    .opacity(0.6)
            }
            .mask(RadialGradient(colors: [.white, .white.opacity(0.4), .clear], center: .center,
                                 startRadius: 10, endRadius: 210))
            .blendMode(.plusLighter)
            .opacity(0.32 + 0.1 * sin(t * 1.3))
        }
    }

    private static let rayons: [Color] = (0..<24).map { i in
        i.isMultiple(of: 2) ? Color(red: 1, green: 0.8, blue: 0.4).opacity(0.55) : .clear
    }
}

/// Anneau doré qui tourne sur la rosace du sol (aplati en perspective par l'appelant).
struct RosaceSol: View {
    var body: some View {
        TimelineView(.animation) { contexte in
            let t = contexte.date.timeIntervalSinceReferenceDate
            ZStack {
                Circle()
                    .stroke(AngularGradient(colors: [.clear, Charte.or, .white, Charte.or, .clear, .clear],
                                            center: .center), lineWidth: 10)
                    .rotationEffect(.degrees(t * 25))
                    .blur(radius: 3)
                Circle()
                    .inset(by: 60)
                    .stroke(AngularGradient(colors: [.clear, .clear, Charte.or.opacity(0.8), .clear],
                                            center: .center), lineWidth: 6)
                    .rotationEffect(.degrees(-t * 35))
                    .blur(radius: 2)
            }
            .blendMode(.plusLighter)
            .opacity(0.45 + 0.15 * sin(t * 0.9))
        }
    }
}

/// Halo chaud d'une lanterne qui vacille.
struct Lanterne: View {
    var phase: Double = 0
    var intensite: Double = 1

    var body: some View {
        TimelineView(.animation(minimumInterval: 1 / 20)) { contexte in
            let t = contexte.date.timeIntervalSinceReferenceDate + phase
            let vacille = 0.75 + 0.15 * sin(t * 7.3) + 0.1 * sin(t * 13.1)
            RadialGradient(colors: [Color(red: 1, green: 0.75, blue: 0.35).opacity(0.9 * intensite * vacille), .clear],
                           center: .center, startRadius: 0, endRadius: 60)
                .scaleEffect(0.9 + 0.1 * vacille)
                .blendMode(.plusLighter)
        }
    }
}

/// Grains de poussière dorée qui montent doucement dans la lumière.
struct PoussiereDoree: View {
    private static let grains: [(x: Double, v: Double, taille: Double, phase: Double)] = (0..<46).map { i in
        let a = Double((i * 7919) % 1000) / 1000
        let b = Double((i * 104_729) % 1000) / 1000
        let c = Double((i * 1_299_709) % 1000) / 1000
        return (x: a, v: 0.012 + 0.03 * b, taille: 1.2 + 2.6 * c, phase: b * 10)
    }

    var body: some View {
        TimelineView(.animation) { contexte in
            let t = contexte.date.timeIntervalSinceReferenceDate
            Canvas { ctx, taille in
                ctx.blendMode = .plusLighter
                for g in Self.grains {
                    let y = 1 - (t * g.v + g.phase).truncatingRemainder(dividingBy: 1)
                    let x = g.x + 0.03 * sin(t * 0.6 + g.phase)
                    let eclat = 0.35 + 0.65 * abs(sin(t * 1.7 + g.phase * 3))
                    let p = CGPoint(x: x * taille.width, y: y * taille.height)
                    let r = g.taille
                    ctx.fill(Path(ellipseIn: CGRect(x: p.x - r * 2.5, y: p.y - r * 2.5, width: r * 5, height: r * 5)),
                             with: .color(Color(red: 1, green: 0.8, blue: 0.4).opacity(0.12 * eclat)))
                    ctx.fill(Path(ellipseIn: CGRect(x: p.x - r / 2, y: p.y - r / 2, width: r, height: r)),
                             with: .color(Color(red: 1, green: 0.92, blue: 0.7).opacity(0.85 * eclat)))
                }
            }
        }
    }
}

// MARK: - Logo et bannières

/// Logo Culture Fight entre deux lauriers, qui flotte, brille et accroche un reflet.
struct LogoHall: View {
    let apparu: Bool
    let reduit: Bool

    var body: some View {
        ZStack {
            HStack(spacing: 0) {
                Image(systemName: "laurel.leading")
                    .resizable().scaledToFit()
                    .frame(maxHeight: 70)
                Spacer(minLength: 60)
                Image(systemName: "laurel.trailing")
                    .resizable().scaledToFit()
                    .frame(maxHeight: 70)
            }
            .foregroundStyle(LinearGradient(colors: [Charte.or, Color(red: 0.7, green: 0.45, blue: 0.1)],
                                            startPoint: .top, endPoint: .bottom))
            .padding(.top, -24)
            .scaleEffect(apparu ? 1 : 0.2)
            .opacity(apparu ? 1 : 0)
            .animation(.spring(duration: 0.9, bounce: 0.45).delay(0.55), value: apparu)
            logo
        }
        .frame(maxWidth: 300)
    }

    @ViewBuilder
    private var logo: some View {
        if let image = Illustrations.partage.ressource("logo", type: "png") {
            Image(uiImage: image)
                .resizable()
                .scaledToFit()
                .modifier(Reflet(actif: !reduit, pause: 2.5))
                .phaseAnimator([false, true]) { vue, haut in
                    vue
                        .offset(y: reduit ? 0 : (haut ? -5 : 5))
                        .shadow(color: Color(red: 0.3, green: 0.6, blue: 1).opacity(haut ? 0.9 : 0.4), radius: haut ? 24 : 10)
                } animation: { _ in
                    .easeInOut(duration: 2.4)
                }
                .scaleEffect(apparu ? 1 : 2.2)
                .opacity(apparu ? 1 : 0)
                .blur(radius: apparu ? 0 : 12)
                .animation(.spring(duration: 0.8, bounce: 0.4).delay(0.3), value: apparu)
                .accessibilityLabel("Culture Fight. Ton savoir est ton arme.")
        } else {
            Text("Culture Fight")
                .font(.titre(40, relativeTo: .largeTitle))
                .lettrageLogo()
        }
    }
}

/// Deux bannières suspendues aux couleurs des domaines, avec leur logo, qui se balancent.
struct BannieresDomaines: View {
    let domaines: [String]
    let apparu: Bool
    let reduit: Bool
    let decalage: Int

    var body: some View {
        HStack(alignment: .top, spacing: 4) {
            ForEach(Array(domaines.enumerated()), id: \.offset) { i, domaine in
                Banniere(domaine: domaine)
                    .frame(width: 34, height: i == 0 ? 92 : 78)
                    .phaseAnimator([false, true]) { vue, a in
                        vue.rotationEffect(.degrees(reduit ? 0 : (a ? 4 : -4)), anchor: .top)
                    } animation: { _ in
                        .easeInOut(duration: 2.6 + Double(i + decalage) * 0.35)
                    }
                    .scaleEffect(x: 1, y: apparu ? 1 : 0, anchor: .top)
                    .animation(.spring(duration: 0.9, bounce: 0.35).delay(0.7 + Double(i + decalage) * 0.1), value: apparu)
            }
        }
        .frame(maxHeight: .infinity, alignment: .top)
        .padding(.top, 4)
        .accessibilityHidden(true)
    }
}

/// Fanion à pointe, couleur du domaine, lisere d'or et logo émail et or.
struct Banniere: View {
    let domaine: String

    var body: some View {
        let couleur = IdentiteDomaine.couleur(domaine)
        FormeBanniere()
            .fill(LinearGradient(colors: [couleur, couleur.opacity(0.55)], startPoint: .top, endPoint: .bottom))
            .overlay(FormeBanniere().stroke(Charte.or, lineWidth: 1.5))
            .overlay(alignment: .top) {
                VStack(spacing: 0) {
                    Capsule().fill(Charte.or).frame(height: 4).padding(.horizontal, -4)
                    if let image = IdentiteDomaine.image(domaine) {
                        Image(uiImage: image)
                            .resizable().scaledToFit()
                            .frame(width: 26, height: 26)
                            .padding(.top, 8)
                    }
                }
            }
            .shadow(color: .black.opacity(0.5), radius: 4, y: 3)
    }
}

struct FormeBanniere: Shape {
    func path(in r: CGRect) -> Path {
        var p = Path()
        p.move(to: CGPoint(x: r.minX, y: r.minY))
        p.addLine(to: CGPoint(x: r.maxX, y: r.minY))
        p.addLine(to: CGPoint(x: r.maxX, y: r.maxY))
        p.addLine(to: CGPoint(x: r.midX, y: r.maxY - r.width * 0.45))
        p.addLine(to: CGPoint(x: r.minX, y: r.maxY))
        p.closeSubpath()
        return p
    }
}

// MARK: - Haut d'écran

/// Jauge de niveau façon verre : écusson de ligue, niveau, Savoir qui se remplit avec un reflet.
struct JaugeHall: View {
    let niveau: Int
    let xp: Int
    let seuil: Int

    private var ligue: Ligue { Ligue(niveau: niveau) }
    private var part: Double { seuil > 0 ? min(1, Double(xp) / Double(seuil)) : 0 }

    var body: some View {
        HStack(spacing: 8) {
            BadgeLigue(ligue: ligue, niveau: niveau, taille: 40)
            VStack(alignment: .leading, spacing: 3) {
                Text("Niv. \(niveau) · \(ligue.nom)")
                    .font(.nom(13, relativeTo: .subheadline))
                    .foregroundStyle(Charte.ivoire)
                    .lineLimit(1)
                    .minimumScaleFactor(0.7)
                ZStack(alignment: .leading) {
                    Capsule().fill(Color.white.opacity(0.15))
                    Capsule()
                        .fill(LinearGradient(colors: [ligue.couleurs.0, ligue.couleurs.1],
                                             startPoint: .leading, endPoint: .trailing))
                        .frame(width: max(6, 92 * part))
                        .modifier(Reflet(actif: true, duree: 2, pause: 3))
                }
                .frame(width: 92, height: 6)
                Text("\(xp) / \(seuil) Savoir")
                    .font(.caption2.monospacedDigit())
                    .foregroundStyle(Charte.ivoire.opacity(0.7))
            }
        }
        .padding(.leading, 4)
        .padding(.trailing, 12)
        .padding(.vertical, 4)
        .background(VerreHall(forme: Capsule()))
        .accessibilityElement(children: .ignore)
        .accessibilityLabel("Niveau \(niveau), ligue \(ligue.nom), \(xp) points de Savoir sur \(seuil) pour le niveau suivant")
    }
}

/// Compteur de Pièces : la pièce tourne sur elle-même de temps en temps, le nombre défile.
struct CompteurPieces: View {
    let pieces: Int
    let reduit: Bool

    var body: some View {
        HStack(spacing: 6) {
            Image(systemName: "dollarsign.circle.fill")
                .font(.title2)
                .symbolRenderingMode(.palette)
                .foregroundStyle(Charte.marine, LinearGradient(colors: [.yellow, .orange], startPoint: .top, endPoint: .bottom))
                .keyframeAnimator(initialValue: 0.0, repeating: !reduit) { vue, angle in
                    vue.rotation3DEffect(.degrees(angle), axis: (0, 1, 0))
                } keyframes: { _ in
                    LinearKeyframe(0, duration: 3)
                    CubicKeyframe(360, duration: 0.9)
                }
            Text("\(pieces)")
                .font(.titre(18, relativeTo: .headline))
                .monospacedDigit()
                .foregroundStyle(Charte.or)
                .contentTransition(.numericText(value: Double(pieces)))
                .animation(.snappy, value: pieces)
            Image(systemName: "plus.circle.fill")
                .foregroundStyle(Charte.ivoire.opacity(0.85))
        }
        .padding(.horizontal, 12)
        .padding(.vertical, 8)
        .background(VerreHall(forme: Capsule()))
        .accessibilityElement(children: .ignore)
        .accessibilityLabel("\(pieces) Pièces")
    }
}

/// Fond « verre bleu nuit » lisere d'or, commun aux éléments de l'accueil.
struct VerreHall<S: Shape>: View {
    let forme: S
    var lueur: Color = Charte.or

    var body: some View {
        forme.fill(.ultraThinMaterial)
            .overlay(forme.fill(LinearGradient(colors: [Charte.marine.opacity(0.75), Color(red: 0.08, green: 0.15, blue: 0.4).opacity(0.6)],
                                               startPoint: .top, endPoint: .bottom)))
            .overlay(forme.stroke(LinearGradient(colors: [lueur.opacity(0.95), lueur.opacity(0.25)],
                                                 startPoint: .top, endPoint: .bottom), lineWidth: 1.2))
            .shadow(color: .black.opacity(0.45), radius: 6, y: 3)
    }
}

// MARK: - Portail « Combattre »

/// Forme d'arche : rectangle surmonté d'un demi-cercle.
struct FormeArche: Shape {
    func path(in r: CGRect) -> Path {
        let rayon = r.width / 2
        var p = Path()
        p.move(to: CGPoint(x: r.minX, y: r.maxY))
        p.addLine(to: CGPoint(x: r.minX, y: r.minY + rayon))
        p.addArc(center: CGPoint(x: r.midX, y: r.minY + rayon), radius: rayon,
                 startAngle: .degrees(180), endAngle: .degrees(0), clockwise: false)
        p.addLine(to: CGPoint(x: r.maxX, y: r.maxY))
        p.closeSubpath()
        return p
    }
}

/// La grande arche du hall devenue portail : tourbillon de lumière, lisere d'or qui court, épées
/// croisées qui pulsent, étincelles qui montent. Toucher le portail l'embrase puis lance le combat.
struct PortailCombat: View {
    let apparu: Bool
    let reduit: Bool
    let action: () -> Void

    @State private var embrase = false

    var body: some View {
        Button {
            guard !embrase else { return }
            withAnimation(.easeIn(duration: 0.28)) { embrase = true }
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.3) {
                action()
                embrase = false
            }
        } label: {
            ZStack {
                tourbillon
                contenu
            }
            .clipShape(FormeArche())
            .overlay(lisere)
            .overlay(FormeArche().fill(.white).opacity(embrase ? 0.85 : 0).blendMode(.plusLighter))
            .scaleEffect(embrase ? 1.06 : 1)
        }
        .buttonStyle(BoutonPresse(echelle: 0.95))
        .sensoryFeedback(.impact(weight: .heavy), trigger: embrase)
        .scaleEffect(apparu ? 1 : 0.3, anchor: .bottom)
        .opacity(apparu ? 1 : 0)
        .animation(.spring(duration: 0.9, bounce: 0.4).delay(0.35), value: apparu)
        .accessibilityLabel("Combattre")
        .accessibilityHint("Compose ton équipe et lance un combat")
    }

    /// Lumière qui tourbillonne dans l'arche, laissant deviner le château derrière.
    private var tourbillon: some View {
        TimelineView(.animation(paused: reduit)) { contexte in
            let t = contexte.date.timeIntervalSinceReferenceDate
            ZStack {
                RadialGradient(colors: [Color(red: 1, green: 0.85, blue: 0.45).opacity(0.75),
                                        Color(red: 1, green: 0.6, blue: 0.15).opacity(0.35), .clear],
                               center: UnitPoint(x: 0.5, y: 0.55), startRadius: 4, endRadius: 140)
                AngularGradient(colors: [.clear, Color(red: 1, green: 0.8, blue: 0.4).opacity(0.5), .clear,
                                         Color(red: 0.5, green: 0.7, blue: 1).opacity(0.35), .clear],
                                center: UnitPoint(x: 0.5, y: 0.55))
                    .rotationEffect(.degrees(t * 40))
                    .scaleEffect(1.6)
                    .blur(radius: 10)
                EtincellesMontantes(t: t)
            }
            .blendMode(.plusLighter)
            .opacity(0.85 + 0.15 * sin(t * 2))
        }
    }

    private var contenu: some View {
        VStack(spacing: 6) {
            Spacer(minLength: 0)
            EpeesCroisees()
                .frame(width: 58, height: 58)
                .phaseAnimator([false, true]) { vue, haut in
                    vue.scaleEffect(reduit ? 1 : (haut ? 1.12 : 0.95))
                        .shadow(color: Charte.or.opacity(haut ? 1 : 0.4), radius: haut ? 16 : 6)
                } animation: { _ in .easeInOut(duration: 1.1) }
            Text("Combattre")
                .font(.titre(22, relativeTo: .title2))
                .foregroundStyle(LinearGradient(colors: [.white, Charte.ivoire, Charte.or],
                                                startPoint: .top, endPoint: .bottom))
                .shadow(color: .black.opacity(0.8), radius: 3, y: 2)
                .minimumScaleFactor(0.6)
                .lineLimit(1)
                .modifier(Reflet(actif: !reduit, duree: 1.6, pause: 2))
            Text("Jouer maintenant")
                .font(.caption.weight(.semibold))
                .foregroundStyle(Charte.ivoire.opacity(0.9))
                .shadow(color: .black, radius: 2)
            Spacer(minLength: 0)
            Spacer(minLength: 0)
        }
        .padding(.horizontal, 6)
        .padding(.top, 30)
    }

    /// Liseré d'or épais et un éclat qui fait le tour de l'arche.
    private var lisere: some View {
        TimelineView(.animation(paused: reduit)) { contexte in
            let t = contexte.date.timeIntervalSinceReferenceDate
            ZStack {
                FormeArche()
                    .stroke(LinearGradient(colors: [Color(red: 1, green: 0.9, blue: 0.55), Charte.or,
                                                    Color(red: 0.6, green: 0.38, blue: 0.08)],
                                           startPoint: .top, endPoint: .bottom), lineWidth: 4)
                FormeArche()
                    .stroke(AngularGradient(colors: [.clear, .clear, .white, Charte.or, .clear, .clear, .clear, .clear],
                                            center: .center, angle: .degrees(t * 120)), lineWidth: 5)
                    .blur(radius: 1.5)
                    .blendMode(.plusLighter)
            }
            .shadow(color: Charte.or.opacity(0.7 + 0.3 * sin(t * 2)), radius: 14)
        }
    }
}

/// Étincelles qui montent du bas du portail.
struct EtincellesMontantes: View {
    let t: Double

    var body: some View {
        Canvas { ctx, taille in
            for i in 0..<18 {
                let graine = Double((i * 7919) % 100) / 100
                let vitesse = 0.25 + 0.35 * Double((i * 31) % 10) / 10
                let avance = (t * vitesse + graine).truncatingRemainder(dividingBy: 1)
                let x = taille.width * (0.15 + 0.7 * graine) + 8 * sin(t * 2 + Double(i))
                let y = taille.height * (1 - avance)
                let r = 1.2 + 1.8 * (1 - avance)
                ctx.fill(Path(ellipseIn: CGRect(x: x - r, y: y - r, width: r * 2, height: r * 2)),
                         with: .color(Color(red: 1, green: 0.85, blue: 0.5).opacity(1 - avance)))
            }
        }
    }
}

/// Deux épées d'or croisées.
struct EpeesCroisees: View {
    var body: some View {
        ZStack {
            epee.rotationEffect(.degrees(42))
            epee.rotationEffect(.degrees(-42))
        }
        .accessibilityHidden(true)
    }

    private var epee: some View {
        FormeEpee()
            .fill(LinearGradient(colors: [Color(red: 1, green: 0.95, blue: 0.75), Charte.or,
                                          Color(red: 0.65, green: 0.4, blue: 0.08)],
                                 startPoint: .top, endPoint: .bottom))
            .overlay(FormeEpee().stroke(Color(red: 0.35, green: 0.2, blue: 0.02), lineWidth: 0.8))
            .shadow(color: .black.opacity(0.6), radius: 2, y: 1)
    }
}

/// Épée verticale : lame pointue, garde, poignée et pommeau.
struct FormeEpee: Shape {
    func path(in r: CGRect) -> Path {
        let w = r.width, h = r.height, cx = r.midX
        var p = Path()
        // Lame.
        p.move(to: CGPoint(x: cx, y: r.minY))
        p.addLine(to: CGPoint(x: cx + w * 0.06, y: r.minY + h * 0.1))
        p.addLine(to: CGPoint(x: cx + w * 0.06, y: r.minY + h * 0.68))
        p.addLine(to: CGPoint(x: cx - w * 0.06, y: r.minY + h * 0.68))
        p.addLine(to: CGPoint(x: cx - w * 0.06, y: r.minY + h * 0.1))
        p.closeSubpath()
        // Garde.
        p.addRoundedRect(in: CGRect(x: cx - w * 0.22, y: r.minY + h * 0.68, width: w * 0.44, height: h * 0.06),
                         cornerSize: CGSize(width: 2, height: 2))
        // Poignée.
        p.addRect(CGRect(x: cx - w * 0.035, y: r.minY + h * 0.74, width: w * 0.07, height: h * 0.16))
        // Pommeau.
        p.addEllipse(in: CGRect(x: cx - w * 0.06, y: r.minY + h * 0.89, width: w * 0.12, height: w * 0.12))
        return p
    }
}

// MARK: - Arches latérales

enum PorteHall: CaseIterable {
    case entrainement, boutique, collection, carte

    var titre: String {
        switch self {
        case .entrainement: return "Entraînement"
        case .boutique: return "Boutique"
        case .collection: return "Collection"
        case .carte: return "Carte"
        }
    }

    var icone: String {
        switch self {
        case .entrainement: return "book.fill"
        case .boutique: return "cart.fill"
        case .collection: return "rectangle.stack.fill"
        case .carte: return "map.fill"
        }
    }

    var couleurs: [Color] {
        switch self {
        case .entrainement: return [Color(red: 1, green: 0.9, blue: 0.6), Charte.or]
        case .boutique: return [.yellow, .orange]
        case .collection: return [Color(red: 0.7, green: 0.6, blue: 1), Color(red: 0.35, green: 0.55, blue: 1)]
        case .carte: return [Color(red: 0.5, green: 0.95, blue: 0.9), .teal]
        }
    }

    var aide: String {
        switch self {
        case .entrainement: return "Choisis un combattant pour t'entraîner seul sur sa spécialité"
        case .boutique: return "Combattants, objets et coffres"
        case .collection: return "Tes combattants et l'album"
        case .carte: return "La carte de Culturia"
        }
    }

    /// Décalage de l'animation de l'icône, pour qu'elles ne bougent pas toutes ensemble.
    var rang: Double {
        switch self {
        case .entrainement: return 0
        case .collection: return 1
        case .boutique: return 2
        case .carte: return 3
        }
    }
}

/// Arche de verre devant une bibliothèque : icône qui sautille à tour de rôle, lisere qui s'allume.
struct ArcheHall: View {
    let porte: PorteHall
    let reduit: Bool
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            VStack(spacing: 6) {
                Spacer(minLength: 0)
                Image(systemName: porte.icone)
                    .font(.system(size: 30, weight: .semibold))
                    .foregroundStyle(LinearGradient(colors: porte.couleurs, startPoint: .top, endPoint: .bottom))
                    .shadow(color: porte.couleurs[1].opacity(0.8), radius: 8)
                    .keyframeAnimator(initialValue: 0.0, repeating: !reduit) { vue, saut in
                        vue.offset(y: -saut).scaleEffect(1 + saut / 60)
                    } keyframes: { _ in
                        LinearKeyframe(0, duration: 1.2 + porte.rang * 0.9)
                        SpringKeyframe(10, duration: 0.25)
                        SpringKeyframe(0, duration: 0.5, spring: .bouncy)
                        LinearKeyframe(0, duration: 3.6 - porte.rang * 0.9)
                    }
                Text(porte.titre)
                    .font(.titre(15, relativeTo: .headline))
                    .foregroundStyle(Charte.ivoire)
                    .lineLimit(1)
                    .minimumScaleFactor(0.6)
                    .shadow(color: .black, radius: 2)
                Spacer(minLength: 0)
            }
            .padding(.horizontal, 6)
            .padding(.top, 14)
            .frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(VerreHall(forme: FormeArche(), lueur: porte.couleurs[1]))
            .overlay(alignment: .top) {
                Image(systemName: "diamond.fill")
                    .font(.system(size: 9))
                    .foregroundStyle(Charte.or)
                    .offset(y: -4)
            }
        }
        .buttonStyle(BoutonPresse())
        .accessibilityLabel(porte.titre)
        .accessibilityHint(porte.aide)
    }
}

// MARK: - Aventures et coffre

/// Carte des Aventures de Culturia : chapitres lus, pastille des nouveaux, livre qui s'illumine.
struct CarteAventures: View {
    let lus: Int
    let total: Int
    let nouveaux: Int
    let reduit: Bool
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            HStack(spacing: 10) {
                Image(systemName: "book.pages.fill")
                    .font(.system(size: 26))
                    .foregroundStyle(LinearGradient(colors: [Charte.ivoire, Charte.or], startPoint: .top, endPoint: .bottom))
                    .frame(width: 50, height: 50)
                    .background(Circle().fill(RadialGradient(colors: [Color(red: 0.5, green: 0.3, blue: 0.9), Charte.marine],
                                                             center: .center, startRadius: 2, endRadius: 30)))
                    .overlay(Circle().stroke(Charte.or, lineWidth: 1.5))
                    .phaseAnimator([false, true]) { vue, a in
                        vue.shadow(color: Color.purple.opacity(nouveaux > 0 && a && !reduit ? 1 : 0.3), radius: a ? 12 : 4)
                    } animation: { _ in .easeInOut(duration: 1.2) }
                VStack(alignment: .leading, spacing: 4) {
                    Text("Aventures")
                        .font(.caption2.weight(.semibold))
                        .foregroundStyle(Charte.ivoire.opacity(0.75))
                    Text("Le Tour de Culturia")
                        .font(.titre(15, relativeTo: .headline))
                        .foregroundStyle(Charte.ivoire)
                        .lineLimit(1)
                        .minimumScaleFactor(0.6)
                    ProgressionChapitres(lus: lus, total: total)
                }
                Spacer(minLength: 0)
            }
            .padding(10)
            .frame(maxHeight: .infinity)
            .background(VerreHall(forme: RoundedRectangle(cornerRadius: 18)))
            .overlay(alignment: .topTrailing) {
                if nouveaux > 0 {
                    Text("\(nouveaux)")
                        .font(.caption2.weight(.heavy))
                        .foregroundStyle(.white)
                        .frame(minWidth: 20, minHeight: 20)
                        .background(Circle().fill(.red))
                        .offset(x: 5, y: -5)
                        .phaseAnimator([1.0, 1.2]) { v, s in v.scaleEffect(reduit ? 1 : s) } animation: { _ in .easeInOut(duration: 0.7) }
                }
            }
        }
        .buttonStyle(BoutonPresse())
        .accessibilityLabel(nouveaux > 0 ? "Aventures de Culturia, \(nouveaux) nouveau chapitre" : "Aventures de Culturia")
        .accessibilityValue("\(lus) chapitres lus sur \(total)")
    }
}

/// Barre de chapitres lus, avec le compte.
struct ProgressionChapitres: View {
    let lus: Int
    let total: Int

    var body: some View {
        HStack(spacing: 6) {
            ZStack(alignment: .leading) {
                Capsule().fill(Color.white.opacity(0.15))
                Capsule()
                    .fill(LinearGradient(colors: [Charte.or, .orange], startPoint: .leading, endPoint: .trailing))
                    .frame(width: max(6, 70 * (total > 0 ? Double(lus) / Double(total) : 0)))
            }
            .frame(width: 70, height: 6)
            Text("\(lus) / \(total)")
                .font(.caption2.monospacedDigit())
                .foregroundStyle(Charte.ivoire.opacity(0.75))
        }
    }
}

/// Coffre gratuit : il se dandine et brille quand il est prêt ; les Pièces gagnées s'envolent.
struct CoffreHall: View {
    let prochain: Date
    let ouvrir: () -> Int?
    let reduit: Bool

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
                VStack(spacing: 2) {
                    Text(pret ? "Coffre gratuit" : "Coffre")
                        .font(.titre(13, relativeTo: .subheadline))
                        .foregroundStyle(Charte.ivoire)
                        .lineLimit(1)
                        .minimumScaleFactor(0.7)
                    Image(systemName: pret ? "gift.fill" : "gift")
                        .font(.system(size: 28))
                        .foregroundStyle(pret ? AnyShapeStyle(LinearGradient(colors: [.yellow, .orange], startPoint: .top, endPoint: .bottom))
                                              : AnyShapeStyle(Color.gray))
                        .shadow(color: .yellow.opacity(pret ? 0.9 : 0), radius: 10)
                        .keyframeAnimator(initialValue: 0.0, repeating: pret && !reduit) { vue, angle in
                            vue.rotationEffect(.degrees(angle), anchor: .bottom)
                        } keyframes: { _ in
                            LinearKeyframe(0, duration: 1.4)
                            SpringKeyframe(-12, duration: 0.12)
                            SpringKeyframe(12, duration: 0.12)
                            SpringKeyframe(-8, duration: 0.12)
                            SpringKeyframe(0, duration: 0.3)
                        }
                    Text(pret ? "Ouvrir !" : BoutonCoffre.attente(jusqua: prochain, depuis: contexte.date))
                        .font(.caption2.weight(.semibold).monospacedDigit())
                        .foregroundStyle(pret ? Charte.or : Charte.ivoire.opacity(0.7))
                        .lineLimit(1)
                        .minimumScaleFactor(0.6)
                }
                .padding(6)
                .frame(maxWidth: .infinity, maxHeight: .infinity)
                .background(VerreHall(forme: RoundedRectangle(cornerRadius: 18), lueur: pret ? .yellow : .gray))
            }
            .buttonStyle(BoutonPresse())
            .disabled(!pret)
            .accessibilityLabel(pret ? "Ouvrir le coffre gratuit" : "Coffre dans \(BoutonCoffre.attente(jusqua: prochain, depuis: contexte.date))")
        }
        .overlay {
            if let gain {
                Text("+\(gain) Pièces")
                    .font(.titre(24))
                    .foregroundStyle(.yellow)
                    .shadow(color: .black.opacity(0.7), radius: 3)
                    .fixedSize()
                    .offset(y: envol ? -110 : 0)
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
}

// MARK: - Dock

/// Menu du bas : Accueil (actif) et les destinations principales.
struct DockHall: View {
    let combattre: () -> Void
    let entrainement: () -> Void
    let collection: () -> Void
    let carte: () -> Void
    let profil: () -> Void

    var body: some View {
        HStack(spacing: 0) {
            element("Accueil", "house.fill", actif: true) {}
            element("Combattre", "flame.fill", action: combattre)
            element("Entraîner", "graduationcap.fill", action: entrainement)
            element("Collection", "rectangle.stack.fill", action: collection)
            element("Carte", "map.fill", action: carte)
            element("Profil", "person.fill", action: profil)
        }
        .padding(5)
        .background(VerreHall(forme: RoundedRectangle(cornerRadius: 24)))
    }

    private func element(_ titre: String, _ icone: String, actif: Bool = false, action: @escaping () -> Void) -> some View {
        Button(action: action) {
            VStack(spacing: 3) {
                Image(systemName: icone)
                    .font(.system(size: 19, weight: .semibold))
                    .symbolEffect(.bounce, value: actif)
                Text(titre)
                    .font(.system(size: 10, weight: .semibold))
                    .lineLimit(1)
                    .minimumScaleFactor(0.7)
            }
            .foregroundStyle(actif ? Charte.or : Charte.ivoire.opacity(0.85))
            .frame(maxWidth: .infinity)
            .padding(.vertical, 7)
            .background {
                if actif {
                    RoundedRectangle(cornerRadius: 18)
                        .fill(LinearGradient(colors: [Charte.or.opacity(0.35), Charte.or.opacity(0.1)], startPoint: .top, endPoint: .bottom))
                        .overlay(RoundedRectangle(cornerRadius: 18).stroke(Charte.or, lineWidth: 1.2))
                        .shadow(color: Charte.or.opacity(0.6), radius: 8)
                }
            }
        }
        .buttonStyle(BoutonPresse())
        .accessibilityLabel(titre)
        .accessibilityAddTraits(actif ? .isSelected : [])
    }
}

// MARK: - Outils

/// Bouton qui s'enfonce et se ressort avec un ressort, avec un retour haptique léger.
struct BoutonPresse: ButtonStyle {
    var echelle: CGFloat = 0.92

    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .scaleEffect(configuration.isPressed ? echelle : 1)
            .brightness(configuration.isPressed ? 0.08 : 0)
            .animation(.spring(duration: 0.3, bounce: 0.5), value: configuration.isPressed)
            .sensoryFeedback(.selection, trigger: configuration.isPressed) { _, presse in presse }
    }
}

/// Reflet lumineux qui balaie la vue de gauche à droite, à intervalles.
struct Reflet: ViewModifier {
    var actif = true
    var duree: Double = 1.4
    var pause: Double = 2.5

    func body(content: Content) -> some View {
        content.overlay {
            if actif {
                TimelineView(.animation) { contexte in
                    let cycle = duree + pause
                    let t = contexte.date.timeIntervalSinceReferenceDate.truncatingRemainder(dividingBy: cycle)
                    let avance = min(1, t / duree)
                    GeometryReader { geo in
                        LinearGradient(colors: [.clear, .white.opacity(0.75), .clear], startPoint: .leading, endPoint: .trailing)
                            .frame(width: geo.size.width * 0.35, height: geo.size.height * 2)
                            .rotationEffect(.degrees(20))
                            .offset(x: -geo.size.width * 0.5 + avance * geo.size.width * 1.6, y: -geo.size.height * 0.5)
                    }
                }
                .mask(content)
                .blendMode(.plusLighter)
                .allowsHitTesting(false)
            }
        }
    }
}
