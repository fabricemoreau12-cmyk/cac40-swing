# Journal de recherche — signaux de retournement CAC 40 (daily / hebdo)

Objectif : trouver un algorithme qui détecte de façon fiable les zones de retournement du CAC 40 à partir de données journalières.

## Protocole

- Résultat mesuré : trade réel, entrée à l'ouverture suivante, objectif +2 ATR, stop −1 ATR (prioritaire si touché le même jour), 15 séances maximum, 3 points de frais. Résultat en R.
- Développement : 1991–2018 (sélection 1991–2012, validation 2013–2018 selon les études).
- Verrou : 2019–2026, ouvert une seule fois par hypothèse fixée à l'avance.
- « Fiable » = avantage qui tient hors échantillon et ressort du hasard (t ≥ 2, comparaison à des sélections aléatoires).

## Études (04/12/2026)

| # | Approche | Résultat hors échantillon | Verdict |
|---|---|---|---|
| 1 | 34 voyants pondérés (score daily / hebdo), walk-forward 8 ans → 2 ans | zones « très vert » mieux que la moyenne, t = 0,8–1,3 | non démontré |
| 2 | 128 conditions, ~350 000 combinaisons (1 à 3) par sens, sélection 1991–2012 | corrélation de rang train / test −0,17 (Call), −0,19 (Put) ; top 20 Calls −0,04 R | échec |
| 3 | Indicateur maison de confluence (11 familles de niveaux), 10 273 contacts | aucune relation entre confluence et réaction | échec |
| 4 | Gradient boosting, 170 variables, réentraînement annuel 2003–2026 | Calls du décile haut +0,19 R (n = 93) ; 8 % des sélections au hasard font aussi bien ; Puts −0,23 R | non démontré |
| 5 | « Le niveau tient-il ? » (modèle sur les contacts) | AUC 0,505 | échec |
| 6 | Réaction aux zones vs niveaux au hasard, à pénétration égale | résistances +4,7 pts (z = 2,4) en développement → **−12,0 pts (z = −2,3) sur le verrou 2019–2026** | rejeté |
| 7 | Séries de marché (S&P 500, Nasdaq 100, DAX, VIX, EUR/USD, taux US, Brent, or) ajoutées au modèle | AUC 0,52–0,54, pas d'amélioration ; balayage de 144 tests : 6 avec |t| > 2 pour ~7 attendus par hasard | échec |
| 8 | Hypothèse « pic de VIX + CAC survendu → Call » | 1991–2018 : −0,08 R (n = 42) ; 2019–2026 : +0,77 R (n = 15) | incohérent, non retenu |
| 10a | Analogues historiques (k = 50 configurations de 20 séances, base CAC 1991–2018), validés sur DAX, S&P 500, Nasdaq 100, Euro Stoxx 50 | corrélation positive au premier passage, due à une fuite (analogues de la même date) ; après exclusion de ±45 jours : corrélations −0,03 à +0,04 | échec |
| 10b | « Langage des bougies » (mots de 3 séances, 6 symboles) découvert sur le CAC | CAC t = 2,7 en découverte ; autres indices t = −0,2 à +0,7 | échec |
| 10c | Régime fractal (variance ratio) × retournement RSI 2 | filtre de régime incohérent d'un indice à l'autre ; la règle RSI 2 seule fonctionne sur S&P 500 (2019–2026 : +0,45 R, t = 3,2) et Nasdaq 100 (+0,33 R, t = 2,3), pas sur CAC, DAX, Euro Stoxx 50 | non applicable au CAC |
| 10d | Calendrier : tournant de mois, semaine d'échéance | tournant de mois net avant 2005 (t = 2 à 2,7 sur 4 indices), quasi nul depuis ; semaine d'échéance : rien | effet disparu |
| 11 | Bougies hebdomadaires : 51 conditions, 766 règles (seules + paires), trade +2 / −1 ATR hebdo sur 10 semaines, découverte CAC 1991–2018, juges DAX / Euro Stoxx 50 | structure transmissible (corrélation de rang CAC ↔ DAX +0,13 Calls, +0,24 Puts). Candidate « repli hebdo en tendance haussière » (voir H1) : CAC +0,30 / +0,28 / +0,83 R sur 1985–2004 / 2005–2018 / 2019–2026 (n = 65, t = 2,2) ; DAX +0,55 R (t = 2,0) ; Euro Stoxx 50 +0,22 R ; S&P 500 mitigé ; Nasdaq 100 négatif. Puts : les meilleures règles échouent sur CAC 2019–2026 | **candidate, non démontrée** (choisie parmi 766 règles) |
| 12 | Alertes par bascules pondérées (méthode décrite de la tradeuse) : 5 indicateurs forts ×2 (MACD/signal, EMA 9/21, Supertrend, cours/Kijun, ±DI), 5 faibles ×1 (RSI 50, stoch %K/%D, CCI 0, cours/milieu Bollinger, momentum 10 j) ; pré-alerte ≥ 4 points basculés en 3 séances, alerte ≥ 6 ; seuils non ajustés | Put : égal ou pire que le hasard partout (CAC 2019–2026 pré-alerte −0,30 R vs −0,08 au hasard). Call : égal au hasard (CAC 2019–2026 avec stop suiveur +0,37 R vs +0,37 R au hasard ; S&P 500 +0,44 vs +0,32 ; DAX +0,27 vs +0,23) | échec — la valeur observée vient de la sortie (stop suiveur), pas de l'alerte |
| 13 | Méthodes publiées, codées sans réglage : TD Sequential (Setup 9, Countdown 13, daily et hebdo), Triple Screen d'Elder (EMA 13 hebdo + stochastique), « 4 éléments » (support + bougie + stochastique + MACD) ; CAC, DAX, Euro Stoxx 50 ; comparaison à des entrées au hasard avec la même sortie | Calls : légèrement mieux que le hasard, jamais significatif ni cohérent sur les 3 marchés (meilleur cas : 4 éléments + stop suiveur, CAC +0,34 R vs +0,11, t = 1,0 ; ES50 +0,63 vs +0,05, t = 1,3). **Puts : nettement pires que le hasard sur le CAC** (4 éléments −0,42 R vs −0,01, t = −3,6 ; Elder 2019–2026 −0,65 vs +0,01, t = −3,2 ; TD Setup 9 sur DAX −0,42 vs −0,07, t = −3,6) | pas de signal fiable ; constat robuste : les signaux de retournement baissier échouent sur le CAC (voir H2) |
| 14 | Robustesse « repli en tendance » (05/12/2026) : 7 déclencheurs × 4 MM hebdo × 2 sorties suiveuses × 6 couples marché–période (336 cases), comparés au hasard **dans la même tendance** ; test de plateau des paramètres | filtre de tendance seul : utile avant 2005, nul ou négatif depuis. Contact de MM : pas de plateau (signe instable) → rejeté. **RSI 2 extrême** : effet dose-réponse (< 2 : +0,28 R ; < 3 : +0,33 ; < 5 : +0,17 ; < 10 : +0,01 vs hasard en tendance, 86–89 % des cases positives). Configuration naturelle RSI 2 < 5 + MM40 hebdo montante + stop 1 / suiveur 2 ATR : **CAC 1991–2026 +0,30 R/trade (n = 166) vs +0,04 au hasard en tendance, 3,6 % des tirages font mieux** ; positif sur 1991–2004 (+0,32), 2005–2018 (+0,24), 2019–2026 (+0,39). DAX : +0,28 vs +0,27 au hasard ; Euro Stoxx 50 : +0,08 vs +0,03 | meilleure candidate CAC, **non démontrée** (choisie après de nombreux essais, ne se transpose pas aux voisins) → H3 |
| 15 | **Score pondéré multi-indicateurs** de repli en tendance : 15 variables (RSI 2, RSI 14, stochastique, CCI, extension MM20/MM50 en ATR, %B, baisses consécutives, rendement 3 j / 5 j, distance au dernier creux, position de clôture, pente MACD, RSI hebdo, volatilité relative), poids appris (logistique, ridge, boosting) dans la tendance MM40 hebdo montante | walk-forward CAC 2003–2026 : logistique +0,31 R (n = 59) mais négatif sur 2003–2010 ; boosting −0,04. **Poids figés appris sur CAC 1991–2018, testés sur 2019–2026** : CAC +0,85 R/trade (n = 25) vs −0,03 au hasard en tendance, 1,2 % des tirages font mieux ; DAX +0,27 vs +0,14 (36,5 %) ; Euro Stoxx 50 +0,55 vs +0,13 (15,7 %). Plateau : 36/36 réglages positifs et au-dessus du hasard | **meilleur résultat de la recherche**, à confirmer → H4 |
| 9 | Retour à la moyenne court terme (famille RSI 2, 6 règles fixées à l'avance, sortie clôture > / < MM5) | développement positif sur les deux moitiés (règle L2 : t = 2,5 puis 3,1, 71–84 % de gagnants) → **verrou 2019–2026 : les 6 règles négatives** (L2 −0,15 R, 58 % de gagnants, n = 31) | rejeté |

## Validation croisée

Depuis l'étude 10, une règle découverte sur le CAC 1991–2018 est figée puis jugée sur DAX, S&P 500, Nasdaq 100 et Euro Stoxx 50 (jamais utilisés pour la sélection), avec exclusion de toute information de la même date.

## Hypothèses enregistrées pour test sur données futures (à partir du 05/12/2026)

- **H1 — repli hebdo en tendance haussière (CAC 40)** : à la clôture du vendredi, si (bougie de la semaine baissière de plus de 1 ATR hebdo ET clôture > MM40 hebdo) OU (3 semaines de baisse consécutives ET MM40 hebdo plus haute qu'il y a 4 semaines) → Call à l'ouverture du lundi, objectif +2 ATR hebdo, stop −1 ATR hebdo, 10 semaines maximum, un seul trade à la fois (10 semaines entre deux entrées). Environ 2 signaux par an. Règle figée : aucune modification autorisée avant le verdict.

- **H2 — échec des retournements baissiers (CAC 40)** : après un signal « 4 éléments » baissier (contact d'une résistance à ±0,5 ATR du dernier sommet confirmé + bougie baissière + stochastique %K qui recroise %D à la baisse, ces trois conditions dans les 3 dernières séances, + histogramme MACD en baisse), le Put perd davantage qu'un Put pris au hasard. Test futur : résultat moyen du Put (stop 1 ATR, suiveur 2 ATR) sur ces signaux < résultat d'un Put au hasard. Conséquence pratique attendue : ne pas prendre de Put sur ces configurations.

- **H3 — repli extrême en tendance haussière (CAC 40)** : à la clôture, si RSI 2 (clôtures) < 5 ET MM40 hebdo (dernière semaine clôturée) plus haute qu'il y a 4 semaines → Call à l'ouverture suivante, stop initial 1 ATR 14, puis stop suiveur à 2 ATR sous le plus haut atteint, 60 séances maximum ; une position à la fois. Environ 4 signaux par an. Attention : un trade historique a perdu −4,4 R (gap à travers le stop) ; pire série −14,3 R. Règle figée.

- **H4 — score pondéré de repli en tendance (CAC 40)** : paramètres figés dans `h4_modele.json` (logistique C = 0,1 apprise sur CAC 1991–2018, 15 variables, seuil = top 5 % des probabilités d'apprentissage). Condition : MM40 hebdo (dernière semaine clôturée) plus haute qu'il y a 4 semaines ET probabilité ≥ seuil → Call à l'ouverture suivante, stop 1 ATR, suiveur 2 ATR, 60 séances max. Poids dominants : RSI hebdo bas (−0,21), RSI 14 haut (+0,15), volatilité relative haute (+0,14), RSI 2 bas (−0,11), loin du dernier creux (+0,11) → « repli court et brutal dans un momentum moyen terme encore fort ». Environ 3 à 4 signaux par an. Règle figée.

## État

Aucun signal de retournement fiable trouvé. La meilleure base mesurée reste le système de l'application « Zones & signaux » (règles A ou B, MM200 montante, stop initial 1 ATR, stop suiveur 2 ATR) : +0,33 R par trade sur 70 trades, 2000–2026.

Le verrou 2019–2026 a servi pour les hypothèses 6, 8 et 9. Les prochaines hypothèses devront être testées sur des données postérieures au 04/12/2026, collectées chaque soir par le workflow (`data/marches/`).
