"""Test de fumée : ouvre la page construite dans Chromium et vérifie qu'elle fonctionne.

Contrôles : aucune erreur JavaScript, 90 réseaux chargés, 25 plans de réseau décodés,
fond de carte précis décodé, coûts financiers et voyageurs perturbés calculés pour chaque réseau,
bascule du panneau Portefeuille, version « Alpha V0.aa.mois.jour.n » affichée, polices de la charte chargées,
aucune requête réseau (page autonome), bascule chaleur / inondation (classes du jaune au rouge, puis en bleus),
plans de réseau masqués par défaut puis tronçons exposés affichés sur Lyon une fois le bouton activé,
regroupements conservés au zoom manuel, tous les points et noms après un clic sur une zone, prospects analysés et séparés du portefeuille, liens utiles,
fiche identité de chaque filiale, calendrier de projet de chaque prospect, aléas feux de forêt (États-Unis), séisme (Autolinee Toscane) et mouvements sociaux (France,
tronçons mis en évidence sur Lyon).

Prérequis : pip install -r requirements-dev.txt && playwright install chromium
Usage     : python scripts/check_page.py [--page docs/<version>.html] [--chrome /chemin/vers/chrome]
La page est autonome : aucune connexion Internet n'est nécessaire.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent


async def run(page_path: Path, chrome: str | None, shot: Path | None) -> int:
    failures: list[str] = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(**({"executable_path": chrome} if chrome else {}))
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        remote: list[str] = []  # la page doit tout contenir : aucune requête hors du fichier
        page.on("request", lambda r: remote.append(r.url) if r.url.startswith(("http:", "https:")) else None)
        await page.goto(page_path.resolve().as_uri())
        await page.wait_for_function("typeof NETL !== 'undefined' && NETL !== null", timeout=60_000)

        await page.wait_for_function("BASEMAP !== null", timeout=30_000)
        n_land = await page.evaluate("BASEMAP.nLand")
        if n_land < 1000:
            failures.append(f"fond de carte incomplet : {n_land} polygones de terre")
        version = await page.evaluate("document.getElementById('version').textContent.trim()")
        if not re.fullmatch(r"Alpha V0\.\d{2}\.(1[0-2]|[1-9])\.([1-9]|[12]\d|3[01])\.[1-9]\d*", version):
            failures.append(f"version mal formée : {version!r} (attendu « Alpha V0.aa.mois.jour.n »)")
        # Montserrat (titres) doit être chargée ; Carlito n'est utilisée qu'à défaut de Parisine Office et de Calibri
        fonts = await page.evaluate("document.fonts.ready.then(() => [...document.fonts].map(f => [f.family.replace(/\"/g, ''), f.status]))")
        if ["Montserrat", "loaded"] not in fonts:
            failures.append(f"police Montserrat non chargée : {fonts}")
        if not any(f == "Carlito" for f, _ in fonts):
            failures.append("police Carlito non intégrée à la page")
        n_networks = await page.evaluate("NETWORKS.length")
        n_lines = await page.evaluate("NETL.length")
        n_prospects = await page.evaluate("NETWORKS.filter((_, i) => isP(i)).length")
        if n_networks - n_prospects != 90 or n_prospects < 1:
            failures.append(f"{n_networks - n_prospects} filiales actives et {n_prospects} prospects (attendu : 90 et au moins 1)")
        lens = await page.evaluate("[FLOOD.win.length, FIN.length, RID.length, LINKS.length, C['hd35|historical|median|1995-2014'].length]")
        if set(lens) != {n_networks}:
            failures.append(f"données de longueurs différentes (fenêtres, budgets, fréquentation, liens, climat) : {lens}")
        bad_links = await page.evaluate("LINKS.filter(d => !d.l.length).length")
        if bad_links:
            failures.append(f"{bad_links} réseau(x) sans lien utile")
        if await page.evaluate("OV.on || map.hasLayer(tempLayer)"):
            failures.append("le calque des températures est affiché sans action de l'utilisateur")
        if await page.evaluate("linesBase.getLayers().length + linesRisk.getLayers().length") or await page.evaluate("LN.on"):
            failures.append("les plans de réseau sont affichés sans action de l'utilisateur")
        if n_lines != 25:
            failures.append(f"{n_lines} plans de réseau au lieu de 25")
        bad_fin = await page.evaluate("NETWORKS.filter((_, i) => !(FIN[i].b > 0 && Number.isFinite(M_HEAT.ssp585[2036][i].fin))).length")
        if bad_fin:
            failures.append(f"{bad_fin} réseau(x) sans coût financier calculable (chaleur)")
        bad_pax = await page.evaluate("NETWORKS.filter((_, i) => !(RID[i].v > 0 && Number.isFinite(M_HEAT.ssp585[2036][i].pax))).length")
        if bad_pax:
            failures.append(f"{bad_pax} réseau(x) sans voyageurs perturbés calculables (chaleur)")

        # Panneau Portefeuille : masqué puis réaffiché, la carte récupère la place libérée
        w0 = await page.evaluate("map.getSize().x")
        await page.click("#panel-toggle")
        hidden = await page.evaluate("getComputedStyle(document.getElementById('panel')).display === 'none'")
        w1 = await page.evaluate("map.getSize().x")
        await page.click("#panel-toggle")
        shown = await page.evaluate("getComputedStyle(document.getElementById('panel')).display !== 'none'")
        if not (hidden and shown and w1 > w0):
            failures.append(f"bascule du panneau : masqué={hidden}, réaffiché={shown}, largeur carte {w0} → {w1} px")

        heat_r5 = await page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--r5').trim()")
        await page.click('#hazards button[data-h="flood"]')
        await page.wait_for_timeout(1500)
        flood_r5 = await page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--r5').trim()")
        if heat_r5 == flood_r5:
            failures.append(f"les classes ne changent pas de couleur avec l'aléa (--r5 = {heat_r5})")
        bad_ff = await page.evaluate("NETWORKS.filter((_, i) => !Number.isFinite(M_FLOOD.ssp585[2036][i].fin) || !Number.isFinite(M_FLOOD.ssp585[2036][i].pax)).length")
        if bad_ff:
            failures.append(f"{bad_ff} réseau(x) sans coût ou voyageurs perturbés calculables (inondation)")
        await page.click('#hazards button[data-h="heat"]')
        await page.wait_for_timeout(1000)
        # Fiche identité (valeurs fictives) pour chaque filiale active
        no_id = await page.evaluate("NETWORKS.map((_, i) => i).filter(i => !isP(i) && !ID_BY[i]).map(i => LABELS[i])")
        if no_id:
            failures.append(f"fiche identité absente pour : {no_id}")
        # Calendrier de gestion de projet (dates fictives) dans la fiche de chaque prospect
        no_cal = await page.evaluate("""() => NETWORKS.map((_, i) => i).filter(isP).filter(i => { openDrawer(i);
            return !(aoStatus(i) && document.querySelectorAll('#d-body .tl li').length === AO_BY[i].jalons.length); }).map(i => LABELS[i])""")
        await page.evaluate("closeDrawer()")
        if no_cal:
            failures.append(f"calendrier du projet absent ou incomplet pour : {no_cal}")
        # Aléas évalués sur une partie des réseaux : feux de forêt (États-Unis), séisme (Autolinee Toscane), mouvements sociaux (France)
        for hz, pays in (("wildfire", "États-Unis"), ("seismic", "Italie"), ("social", "France")):
            await page.click(f'#hazards button[data-h="{hz}"]')
            await page.wait_for_timeout(1200)
            res = await page.evaluate("""() => { const s = NETWORKS.map((_, i) => i).filter(i => inScope(i)); openDrawer(s[0]);
                return { n: s.length, vis: visible().length, pays: [...new Set(s.map(i => NETWORKS[i].pays))],
                  bad: s.filter(i => !['score', 'fin', 'pax'].every(k => Number.isFinite(M.ssp585[2036][i][k]))).length,
                  fiche: document.getElementById('d-body').textContent.includes('Fiche identité') }; }""")
            if not res["n"] or res["vis"] != res["n"] or res["bad"] or res["pays"] != [pays] or not res["fiche"]:
                failures.append(f"aléa {hz} : {res} (attendu : réseaux de {pays} seulement, tous calculés, fiche identité affichée)")
        await page.click('#hazards button[data-h="wildfire"]')
        await page.wait_for_timeout(1000)
        wf = await page.evaluate("[!!wfCountyLayer && map.hasLayer(wfCountyLayer), !!wfFireLayer && map.hasLayer(wfFireLayer), WILDFIRE.feux.length]")
        if not (wf[0] and wf[1] and wf[2] > 100):
            failures.append(f"feux de forêt : zones de feu probable affichées={wf[0]}, grands feux affichés={wf[1]}, {wf[2]} feux historiques")
        await page.click('#hazards button[data-h="seismic"]')
        await page.wait_for_timeout(800)
        if await page.evaluate("NETWORKS.filter((_, i) => SEIS_BY[i]).length") != 1 or not await page.evaluate("!!seisLayer"):
            failures.append("séisme : attendu sur le seul réseau Autolinee Toscane, avec le calque des zones")
        await page.click('#hazards button[data-h="social"]')
        await page.wait_for_timeout(800)
        await page.evaluate("() => { closeDrawer(); map.setView([45.756, 4.842], 14, { animate: false }); }")  # Lyon
        await page.wait_for_timeout(1500)
        n_soc = await page.evaluate("linesRisk.getLayers().length")
        if not await page.evaluate("LN.on") or n_soc == 0:
            failures.append(f"mouvements sociaux : plans de réseau affichés={await page.evaluate('LN.on')}, {n_soc} tronçon(s) mis en évidence à Lyon")
        await page.click('#hazards button[data-h="heat"]')
        await page.wait_for_timeout(1000)
        if await page.evaluate("LN.on"):
            failures.append("retour à la chaleur : les plans de réseau devraient retrouver leur état (masqués)")
        # Zoom manuel sur la France : les réseaux restent regroupés, sans noms placés
        count = "() => ({ clusters: document.querySelectorAll('.cluster').length, names: document.querySelectorAll('.pt-label.on').length })"
        await page.evaluate("() => map.setView([46.5, 2.5], 6, { animate: false })")
        await page.wait_for_timeout(1000)
        manual = await page.evaluate(count)
        if not manual["clusters"] or manual["names"]:
            failures.append(f"zoom manuel : {manual} (attendu : des regroupements et aucun nom placé)")
        await page.evaluate("() => map.setView([30, 20], 3, { animate: false })")
        await page.wait_for_timeout(600)
        # Clic sur « France » : toujours regroupé pendant le vol, tout est détaillé à l'arrivée
        await page.click('#zones button[data-z="2"]')
        await page.wait_for_timeout(250)
        flying = await page.evaluate("state.focus")
        await page.wait_for_timeout(1800)
        labels = await page.evaluate("""() => ({ clusters: document.querySelectorAll('.cluster').length,
            missing: NETWORKS.map((n, i) => i).filter(i => NETWORKS[i].pays === 'France' && !(markers[i].getElement() && markers[i].getElement().querySelector('.pt-label.on'))) })""")
        if flying or labels["clusters"] or labels["missing"]:
            failures.append(f"clic sur France : détaillé pendant le vol={flying}, {labels['clusters']} regroupement(s), noms absents pour {labels['missing']}")
        # Dézoomer ramène la vue regroupée
        await page.evaluate("() => map.setZoom(map.getZoom() - 1, { animate: false })")
        await page.wait_for_timeout(1000)
        back = await page.evaluate(count)
        if not back["clusters"] or back["names"]:
            failures.append(f"après dézoom : {back} (attendu : retour aux regroupements)")
        await page.evaluate("() => { const n = NETWORKS[74]; map.setView([n.la, n.lo], 12); }")  # Lyon
        await page.wait_for_timeout(1200)
        await page.click("#ln-on")  # les plans s'affichent à la demande
        await page.wait_for_timeout(1500)
        n_risk = await page.evaluate("linesRisk.getLayers().length")
        if n_risk == 0:
            failures.append("aucun tronçon exposé affiché sur Lyon (aléa chaleur)")
        if shot:
            await page.screenshot(path=str(shot))
        await browser.close()

    failures += [f"erreur JavaScript : {e}" for e in errors]
    failures += [f"requête réseau : {u}" for u in remote]
    print(f"{version} · réseaux : {n_networks} · plans de réseau : {n_lines} · tronçons exposés affichés (Lyon, chaleur) : {n_risk}")
    for f in failures:
        print("ÉCHEC :", f)
    print("OK" if not failures else f"{len(failures)} problème(s)")
    return 1 if failures else 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    current = json.loads((ROOT / "version.json").read_text(encoding="utf-8"))["version"]
    ap.add_argument("--page", type=Path, default=ROOT / "docs" / f"{current}.html")
    ap.add_argument("--chrome", help="exécutable Chrome/Chromium à utiliser (facultatif)")
    ap.add_argument("--screenshot", type=Path, help="enregistre une capture de la page")
    args = ap.parse_args()
    sys.exit(asyncio.run(run(args.page, args.chrome, args.screenshot)))


if __name__ == "__main__":
    main()
