import SwiftUI
import SwiftData

/// Aventures de Culturia (tâche 149) : la liste des chapitres, ouverts par les victoires,
/// leur lecture case par case façon BD et le quiz de fin.
struct AventuresView: View {
    let joueur: Joueur
    let retour: () -> Void

    @State private var ouverte: Aventure?

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 14) {
                    Text("Des histoires entre combattants pour apprendre en s'amusant. Chaque victoire rapproche du chapitre suivant.")
                        .font(.subheadline)
                        .foregroundStyle(.secondary)
                        .multilineTextAlignment(.center)
                        .padding(.horizontal)
                    ForEach(Aventures.toutes) { a in
                        Button {
                            if joueur.aventureDebloquee(a) {
                                ServiceSons.partage.jouer(.carte)
                                ouverte = a
                            } else {
                                ServiceSons.partage.jouer(.erreur)
                            }
                        } label: {
                            CarteChapitre(aventure: a, joueur: joueur)
                        }
                        .buttonStyle(.plain)
                    }
                    if Aventures.toutes.isEmpty {
                        ContentUnavailableView("Aucune aventure", systemImage: "book.closed")
                    }
                }
                .padding()
            }
            .background(Charte.marine.ignoresSafeArea())
            .navigationTitle("Aventures")
            .navigationBarTitleDisplayMode(.inline)
            .toolbarBackground(.visible, for: .navigationBar)
            .toolbar {
                ToolbarItem(placement: .topBarLeading) { Button("Retour", action: retour) }
            }
            .fullScreenCover(item: $ouverte) { a in
                LectureAventureView(aventure: a, joueur: joueur) { ouverte = nil }
            }
        }
    }
}

/// Un chapitre dans la liste : verrouillé, nouveau, lu, avec le score du quiz.
private struct CarteChapitre: View {
    let aventure: Aventure
    let joueur: Joueur

    private var debloquee: Bool { joueur.aventureDebloquee(aventure) }
    private var lieuEtPays: String {
        guard let pays = aventure.paysDuMonde else { return aventure.lieu }
        return aventure.lieu + " · " + pays.nom
    }
    private var couleur: Color {
        IdentiteDomaine.couleur(aventure.paysDuMonde?.domaine ?? "")
    }

    var body: some View {
        HStack(spacing: 14) {
            ZStack {
                Circle().fill(couleur.gradient)
                Text("\(aventure.ordre)")
                    .font(.titre(26, relativeTo: .title))
                    .foregroundStyle(.white)
            }
            .frame(width: 56, height: 56)
            .overlay(Circle().stroke(Charte.or, lineWidth: 2))
            VStack(alignment: .leading, spacing: 4) {
                Text(aventure.titre)
                    .font(.titre(17, relativeTo: .headline))
                    .foregroundStyle(Charte.ivoire)
                Label(aventure.nomType, systemImage: aventure.symboleType)
                    .font(.caption.weight(.semibold))
                    .foregroundStyle(Charte.or)
                Text(lieuEtPays)
                    .font(.caption)
                    .foregroundStyle(.secondary)
                if debloquee {
                    Text(aventure.objectif)
                        .font(.footnote)
                        .foregroundStyle(Charte.ivoire.opacity(0.85))
                        .lineLimit(3)
                }
                etat
            }
            Spacer(minLength: 0)
            Image(systemName: debloquee ? "chevron.right" : "lock.fill")
                .foregroundStyle(debloquee ? Charte.or : .secondary)
        }
        .padding(14)
        .background(RoundedRectangle(cornerRadius: 18).fill(Color.white.opacity(debloquee ? 0.08 : 0.04)))
        .overlay(RoundedRectangle(cornerRadius: 18).stroke(couleur.opacity(debloquee ? 0.8 : 0.3), lineWidth: 1.5))
        .opacity(debloquee ? 1 : 0.6)
        .accessibilityElement(children: .combine)
    }

    @ViewBuilder private var etat: some View {
        if !debloquee {
            let reste = aventure.deblocage.victoires - joueur.victoires
            Text("Encore \(reste) victoire\(reste > 1 ? "s" : "") pour l'ouvrir")
                .font(.caption.weight(.bold))
                .foregroundStyle(.orange)
        } else if let score = joueur.aventuresQuiz[aventure.id] {
            Text("Lu · quiz \(score)/\(aventure.quiz.count)")
                .font(.caption.weight(.bold))
                .foregroundStyle(.green)
        } else if joueur.aventureLue(aventure) {
            Text("Lu · quiz à faire")
                .font(.caption.weight(.bold))
                .foregroundStyle(.yellow)
        } else {
            Text("Nouveau !")
                .font(.caption.weight(.heavy))
                .foregroundStyle(.black)
                .padding(.horizontal, 8)
                .padding(.vertical, 2)
                .background(Capsule().fill(Charte.or))
        }
    }
}

// MARK: - Lecture

/// La lecture d'un chapitre : une case par page, puis le quiz de fin.
struct LectureAventureView: View {
    let aventure: Aventure
    let joueur: Joueur
    let fermer: () -> Void

    @Environment(\.modelContext) private var contexte
    @State private var page = 0
    @State private var enQuiz = false

    var body: some View {
        ZStack {
            Charte.marine.ignoresSafeArea()
            if enQuiz {
                QuizAventureView(aventure: aventure, joueur: joueur, relire: {
                    page = 0
                    enQuiz = false
                }, fermer: fermer)
                .transition(.move(edge: .trailing))
            } else {
                VStack(spacing: 0) {
                    entete
                    TabView(selection: $page) {
                        ForEach(Array(aventure.cases.enumerated()), id: \.offset) { i, c in
                            PlancheBD(planche: c, numero: i + 1, domaine: aventure.paysDuMonde?.domaine ?? "",
                                      illustration: aventure.illustration(case: i + 1))
                                .tag(i)
                        }
                    }
                    .tabViewStyle(.page(indexDisplayMode: .never))
                    piedDePage
                }
                .transition(.move(edge: .leading))
            }
        }
        .animation(.spring(duration: 0.45), value: enQuiz)
        .onChange(of: page) { _, _ in ServiceSons.partage.jouer(.carte) }
    }

    private var entete: some View {
        HStack {
            Button(action: fermer) {
                Image(systemName: "xmark.circle.fill")
                    .font(.title2)
                    .foregroundStyle(.secondary)
            }
            .accessibilityLabel("Fermer")
            VStack(alignment: .leading, spacing: 0) {
                Text("Chapitre \(aventure.ordre)")
                    .font(.caption.weight(.semibold))
                    .foregroundStyle(Charte.or)
                Text(aventure.titre)
                    .font(.titre(18, relativeTo: .headline))
                    .foregroundStyle(Charte.ivoire)
                    .lineLimit(1)
                    .minimumScaleFactor(0.7)
            }
            Spacer()
        }
        .padding(.horizontal)
        .padding(.vertical, 8)
    }

    private var piedDePage: some View {
        let derniere = page >= aventure.cases.count - 1
        return HStack(spacing: 12) {
            Button {
                withAnimation { page = max(0, page - 1) }
            } label: {
                Image(systemName: "chevron.left").frame(width: 30)
            }
            .buttonStyle(.bordered)
            .disabled(page == 0)
            .accessibilityLabel("Case précédente")
            ProgressView(value: Double(page + 1), total: Double(max(1, aventure.cases.count)))
                .tint(Charte.or)
                .overlay(alignment: .top) {
                    Text("Case \(page + 1) / \(aventure.cases.count)")
                        .font(.caption2.monospacedDigit())
                        .foregroundStyle(.secondary)
                        .offset(y: -16)
                }
            Button {
                if derniere {
                    joueur.marquerLue(aventure)
                    Sauvegarde.enregistrer(contexte)
                    ServiceSons.partage.jouer(.question)
                    enQuiz = true
                } else {
                    withAnimation { page += 1 }
                }
            } label: {
                Text(derniere ? "Quiz" : "Suivant")
                    .font(.titre(15, relativeTo: .headline))
                    .frame(minWidth: 70)
            }
            .buttonStyle(.borderedProminent)
            .tint(derniere ? .orange : Charte.or.opacity(0.85))
        }
        .padding(.horizontal)
        .padding(.top, 18)
        .padding(.bottom, 10)
    }
}

/// Une case de BD : le lieu, le récitatif (narration) et les bulles des combattants, en alternance gauche et droite.
struct PlancheBD: View {
    let planche: CaseAventure
    let numero: Int
    let domaine: String
    /// Image de la scène (tâche 233) ; sans elle, la case garde le fond aux couleurs du domaine.
    var illustration: UIImage? = nil

    @State private var visibles = 0
    @Environment(\.accessibilityReduceMotion) private var reduireAnimations

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 14) {
                if let illustration {
                    Image(uiImage: illustration)
                        .resizable()
                        .aspectRatio(3 / 2, contentMode: .fit)
                        .clipShape(RoundedRectangle(cornerRadius: 4))
                        .overlay(RoundedRectangle(cornerRadius: 4).stroke(.black, lineWidth: 3))
                        .accessibilityHidden(true)
                }
                HStack {
                    Label(planche.lieu, systemImage: "mappin.and.ellipse")
                        .font(.caption.weight(.bold))
                        .foregroundStyle(.black)
                        .padding(.horizontal, 10)
                        .padding(.vertical, 4)
                        .background(Capsule().fill(Charte.or))
                    Spacer()
                }
                Text(planche.narration)
                    .font(.system(.callout, design: .serif).italic())
                    .foregroundStyle(.black.opacity(0.85))
                    .padding(12)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .background(Rectangle().fill(Color(red: 1, green: 0.95, blue: 0.7)))
                    .overlay(Rectangle().stroke(.black, lineWidth: 2))
                ForEach(Array(planche.bulles.enumerated()), id: \.offset) { i, bulle in
                    BulleBD(bulle: bulle, aDroite: i % 2 == 1)
                        .opacity(i < visibles ? 1 : 0)
                        .offset(y: i < visibles ? 0 : 14)
                }
            }
            .padding(14)
            .background(fond)
            .clipShape(RoundedRectangle(cornerRadius: 6))
            .overlay(RoundedRectangle(cornerRadius: 6).stroke(.black, lineWidth: 4))
            .overlay(RoundedRectangle(cornerRadius: 6).stroke(.white.opacity(0.9), lineWidth: 1.5).padding(3))
            .padding(.horizontal, 14)
            .padding(.vertical, 6)
        }
        .onAppear(perform: afficherBulles)
    }

    private var fond: some View {
        ZStack {
            IdentiteDomaine.couleur(domaine).opacity(0.55)
            if let vignette = IdentiteDomaine.image(domaine) {
                Image(uiImage: vignette)
                    .resizable()
                    .scaledToFill()
                    .opacity(0.25)
            }
            LinearGradient(colors: [.clear, .black.opacity(0.35)], startPoint: .top, endPoint: .bottom)
        }
    }

    private func afficherBulles() {
        guard visibles < planche.bulles.count else { return }
        if reduireAnimations {
            visibles = planche.bulles.count
            return
        }
        for i in 0..<planche.bulles.count {
            withAnimation(.spring(duration: 0.4, bounce: 0.3).delay(0.25 + Double(i) * 0.45)) {
                visibles = max(visibles, i + 1)
            }
        }
    }
}

/// Une bulle : le portrait du combattant, son nom et sa réplique.
private struct BulleBD: View {
    let bulle: BulleAventure
    let aDroite: Bool

    var body: some View {
        HStack(alignment: .top, spacing: 8) {
            if aDroite { Spacer(minLength: 24) } else { portrait }
            VStack(alignment: aDroite ? .trailing : .leading, spacing: 3) {
                Text(bulle.modele?.nom ?? bulle.combattant)
                    .font(.nom(13, relativeTo: .caption))
                    .foregroundStyle(Charte.or)
                    .shadow(color: .black, radius: 2)
                Text(bulle.texte)
                    .font(.callout)
                    .foregroundStyle(.black)
                    .padding(.horizontal, 12)
                    .padding(.vertical, 9)
                    .background(RoundedRectangle(cornerRadius: 16).fill(.white))
                    .overlay(RoundedRectangle(cornerRadius: 16).stroke(.black, lineWidth: 2))
                    .fixedSize(horizontal: false, vertical: true)
            }
            if aDroite { portrait } else { Spacer(minLength: 24) }
        }
        .accessibilityElement(children: .combine)
    }

    @ViewBuilder private var portrait: some View {
        Group {
            if let m = bulle.modele {
                IllustrationCombattant(modele: m, taille: 20)
            } else {
                Color.gray
            }
        }
        .frame(width: 58, height: 58)
        .clipShape(Circle())
        .overlay(Circle().stroke(.black, lineWidth: 2.5))
        .overlay(Circle().stroke(Charte.or, lineWidth: 1).padding(2))
    }
}

// MARK: - Quiz de fin

/// Les 3 questions de fin de chapitre. La première fois, chaque bonne réponse rapporte des Pièces et du Savoir.
struct QuizAventureView: View {
    let aventure: Aventure
    let joueur: Joueur
    let relire: () -> Void
    let fermer: () -> Void

    @Environment(\.modelContext) private var contexte
    @State private var index = 0
    @State private var choisi: String?
    @State private var bonnes = 0
    @State private var gain: (pieces: Int, savoir: Int)?
    @State private var dejaRecompense = false
    @State private var termine = false

    var body: some View {
        VStack(spacing: 16) {
            HStack {
                Button(action: fermer) {
                    Image(systemName: "xmark.circle.fill").font(.title2).foregroundStyle(.secondary)
                }
                .accessibilityLabel("Fermer")
                Spacer()
                Text(termine ? "Bilan" : "Question \(index + 1) / \(aventure.quiz.count)")
                    .font(.titre(16, relativeTo: .headline))
                    .foregroundStyle(Charte.or)
                Spacer()
                Color.clear.frame(width: 28, height: 28)
            }
            .padding(.horizontal)
            if termine { bilan } else if aventure.quiz.indices.contains(index) { question(aventure.quiz[index]) }
        }
        .padding(.vertical, 8)
        .onAppear { dejaRecompense = joueur.quizFait(aventure) }
    }

    private func question(_ q: QuestionAventure) -> some View {
        ScrollView {
            VStack(spacing: 14) {
                Text(q.enonce)
                    .font(.titre(19, relativeTo: .title3))
                    .foregroundStyle(Charte.ivoire)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)
                ForEach(q.choix, id: \.self) { c in
                    Button { repondre(c, a: q) } label: {
                        HStack {
                            Text(c).multilineTextAlignment(.leading)
                            Spacer()
                            if let choisi, c == q.bonne {
                                Image(systemName: "checkmark.circle.fill")
                            } else if choisi == c {
                                Image(systemName: "xmark.circle.fill")
                            }
                        }
                        .font(.body.weight(.semibold))
                        .foregroundStyle(.white)
                        .padding()
                        .frame(maxWidth: .infinity)
                        .background(RoundedRectangle(cornerRadius: 14).fill(couleur(c, q)))
                    }
                    .buttonStyle(.plain)
                    .disabled(choisi != nil)
                }
                if choisi != nil {
                    VStack(alignment: .leading, spacing: 6) {
                        Text("Le savais-tu ?")
                            .font(.titre(15, relativeTo: .headline))
                            .foregroundStyle(Charte.or)
                        Text(q.explication)
                            .font(.callout)
                            .foregroundStyle(Charte.ivoire)
                        if let url = URL(string: q.source) {
                            Link("Source", destination: url).font(.caption)
                        }
                    }
                    .padding()
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .background(RoundedRectangle(cornerRadius: 14).fill(Charte.or.opacity(0.12)))
                    Button(action: suivante) {
                        Text(index + 1 < aventure.quiz.count ? "Question suivante" : "Voir le bilan")
                            .font(.titre(17, relativeTo: .headline))
                            .frame(maxWidth: .infinity)
                    }
                    .buttonStyle(.borderedProminent)
                    .controlSize(.large)
                    .tint(.orange)
                }
            }
            .padding()
        }
    }

    private func couleur(_ c: String, _ q: QuestionAventure) -> Color {
        guard choisi != nil else { return Color.white.opacity(0.12) }
        if c == q.bonne { return .green.opacity(0.75) }
        if c == choisi { return .red.opacity(0.75) }
        return Color.white.opacity(0.06)
    }

    private func repondre(_ c: String, a q: QuestionAventure) {
        choisi = c
        if c == q.bonne {
            bonnes += 1
            ServiceSons.partage.jouer(.bonneReponse)
        } else {
            ServiceSons.partage.jouer(.mauvaiseReponse)
        }
    }

    private func suivante() {
        if index + 1 < aventure.quiz.count {
            choisi = nil
            index += 1
        } else {
            let resultat = joueur.terminerQuiz(aventure, bonnes: bonnes)
            Sauvegarde.enregistrer(contexte)
            gain = resultat
            if resultat.pieces > 0 { ServiceSons.partage.jouer(.pieces) } else { ServiceSons.partage.jouer(.victoire) }
            termine = true
        }
    }

    private var bilan: some View {
        VStack(spacing: 18) {
            Spacer()
            Text("\(bonnes) / \(aventure.quiz.count)")
                .font(.titre(56, relativeTo: .largeTitle))
                .foregroundStyle(Charte.or)
            Text(bonnes == aventure.quiz.count ? "Sans faute !" : bonnes >= 2 ? "Bien joué !" : "Relis le chapitre et retente ta chance.")
                .font(.titre(20, relativeTo: .title3))
                .foregroundStyle(Charte.ivoire)
            if let gain, gain.pieces > 0 {
                HStack(spacing: 18) {
                    Label("+\(gain.pieces) Pièces", systemImage: "dollarsign.circle.fill").foregroundStyle(.yellow)
                    Label("+\(gain.savoir) Savoir", systemImage: "brain.head.profile").foregroundStyle(.cyan)
                }
                .font(.headline)
            } else if dejaRecompense {
                Text("Chapitre déjà récompensé : ce quiz sert d'entraînement.")
                    .font(.footnote)
                    .foregroundStyle(.secondary)
                    .multilineTextAlignment(.center)
            }
            Spacer()
            HStack(spacing: 12) {
                Button("Relire", action: relire)
                    .buttonStyle(.bordered)
                    .controlSize(.large)
                Button(action: fermer) {
                    Text("Terminer").font(.titre(17, relativeTo: .headline)).frame(maxWidth: .infinity)
                }
                .buttonStyle(.borderedProminent)
                .controlSize(.large)
                .tint(.orange)
            }
        }
        .padding()
    }
}
