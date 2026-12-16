"""Idealisierter Kraftvergleich fuer das Werkstattgespraech, kein Sicherheitsnachweis."""

import math


def riegelkraft_kgf(winkel_grad, reibwert, axiallast_kgf):
    """Horizontale Kraft am idealen Keil, der gegen eine Vertikallast angehoben wird."""
    steigung = math.tan(math.radians(winkel_grad))
    # Coulomb-Reibung wirkt der angenommenen Gleitbewegung auf der Flanke entgegen.
    return axiallast_kgf * (steigung + reibwert) / (1 - reibwert * steigung)


def main():
    print("IDEALISIERTES KEILMODELL - KEIN SICHERHEITSNACHWEIS")
    print("F_Riegel = P * (tan(alpha) + mu) / (1 - mu * tan(alpha))")
    print("Annahme: rechtwinklige Riegelkraft hebt eine konstante axiale Last")
    print("ueber eine ebene, zusammenhaengend gleitende Flanke an.")
    print("100 kgf Stuetzlast wirken hier VEREINFACHT voll axial am Zahn;")
    print("die Zugfeder wird mit 3,5 kgf gleichsinnig hinzugerechnet.")
    print("Bei 0 kgf Stuetzlast wird Zahnkontakt durch die Zugfeder angenommen.")
    print("Blattfeder, Fuehrung, Hebel, Stosslast und Zahngeometrie fehlen.")
    print("1 kgf entspricht der Gewichtskraft von 1 kg, ca. 9,81 N.")
    print("Keine Aussage ueber tatsaechliche Ausloesekraft oder Selbsthemmung!")
    print()
    print("Winkel  Zustand          mu   Stuetzlast  P axial  Riegelkraft")

    zustaende = (("trocken", 0.15), ("nass/fettig", 0.06))
    for winkel in (7, 10):
        for zustand, reibwert in zustaende:
            for stuetzlast in (100.0, 0.0):
                axiallast = stuetzlast + 3.5
                kraft = riegelkraft_kgf(winkel, reibwert, axiallast)
                print(
                    f"{winkel:>4} Grad  {zustand:<12} {reibwert:.2f}"
                    f"  {stuetzlast:>7.1f} kgf {axiallast:>6.1f} kgf"
                    f"  {kraft:>7.2f} kgf"
                )


if __name__ == "__main__":
    main()
