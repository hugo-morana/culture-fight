import SwiftUI
import WebKit

/// Palais mental 3D de la collection (tâche 235) : une pièce par domaine, un panneau par famille,
/// un emplacement par spécialité, soit 10 pièces de 100 emplacements. Le moteur est celui des palais
/// de Hugo (Three.js, `palais/src/template.html`), embarqué dans l'app : `palais.html` et
/// `three.min.js` dans les ressources, les illustrations des combattants lues sur place.
/// Le catalogue et les combattants possédés sont transmis à la page au chargement.
struct PalaisView: View {
    let possedes: Set<String>
    /// Combattant où ouvrir le palais (sinon le dernier emplacement visité).
    var depart: String? = nil

    @Environment(\.dismiss) private var dismiss
    @State private var fiche: ModeleCombattant?

    var body: some View {
        PalaisWeb(script: Self.script(possedes: possedes, depart: depart),
                  fermer: { dismiss() },
                  ouvrirFiche: { id in fiche = Catalogue.prototype.first { $0.id == id } })
            .ignoresSafeArea()
            .background(Color(red: 0.04, green: 0.06, blue: 0.16).ignoresSafeArea())
            .statusBarHidden()
            .sheet(item: $fiche) { modele in FicheCombattantView(modele: modele) }
    }

    /// Données injectées avant le chargement de la page : catalogue, possédés, point de départ.
    static func script(possedes: Set<String>, depart: String?) -> String {
        let donnees: [[String: String]] = Catalogue.prototype.map { m in
            ["id": m.id, "nom": m.nom, "style": m.style, "spe": m.specialite.nom,
             "fam": m.specialite.famille, "dom": m.specialite.domaine, "rar": m.rarete.rawValue]
        }
        func json(_ objet: Any) -> String {
            guard let data = try? JSONSerialization.data(withJSONObject: objet),
                  let texte = String(data: data, encoding: .utf8) else { return "[]" }
            return texte
        }
        var script = "window.CF_DONNEES=\(json(donnees));window.CF_POSSEDES=\(json(Array(possedes)));"
        if let depart { script += "window.CF_DEPART=\(json([depart]))[0];" }
        return script
    }
}

/// La page du palais dans une vue web, avec un canal de messages : fermer, ouvrir une fiche.
struct PalaisWeb: UIViewRepresentable {
    let script: String
    let fermer: () -> Void
    let ouvrirFiche: (String) -> Void

    func makeCoordinator() -> Coordinateur { Coordinateur(self) }

    func makeUIView(context: Context) -> WKWebView {
        let config = WKWebViewConfiguration()
        let controleur = WKUserContentController()
        controleur.addUserScript(WKUserScript(source: script, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        controleur.add(Relais(context.coordinator), name: "culture")
        config.userContentController = controleur
        config.allowsInlineMediaPlayback = true
        let vue = WKWebView(frame: .zero, configuration: config)
        vue.isOpaque = false
        vue.backgroundColor = UIColor(red: 0.04, green: 0.06, blue: 0.16, alpha: 1)
        vue.scrollView.isScrollEnabled = false
        vue.scrollView.bounces = false
        vue.scrollView.contentInsetAdjustmentBehavior = .never
        if let url = Bundle.module.url(forResource: "palais", withExtension: "html")
            ?? Bundle.main.url(forResource: "palais", withExtension: "html") {
            vue.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
        }
        return vue
    }

    func updateUIView(_ vue: WKWebView, context: Context) {
        context.coordinator.parent = self
    }

    static func dismantleUIView(_ vue: WKWebView, coordinator: Coordinateur) {
        vue.configuration.userContentController.removeScriptMessageHandler(forName: "culture")
    }

    final class Coordinateur {
        var parent: PalaisWeb
        init(_ parent: PalaisWeb) { self.parent = parent }

        func recevoir(_ corps: Any) {
            guard let message = corps as? [String: Any] else { return }
            if message["fermer"] != nil { parent.fermer() }
            if let id = message["fiche"] as? String { parent.ouvrirFiche(id) }
        }
    }

    /// Intermédiaire faible : la vue web retient son gestionnaire de messages.
    final class Relais: NSObject, WKScriptMessageHandler {
        weak var coordinateur: Coordinateur?
        init(_ coordinateur: Coordinateur) { self.coordinateur = coordinateur }

        func userContentController(_ controleur: WKUserContentController, didReceive message: WKScriptMessage) {
            coordinateur?.recevoir(message.body)
        }
    }
}
