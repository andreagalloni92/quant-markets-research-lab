# Bitcoin, oro, Nasdaq e VIX: correlazioni, regimi e il test dell'«oro digitale»

## Abstract

Vengono stimate le correlazioni tra rendimenti logaritmici settimanali di Bitcoin, oro e Nasdaq e variazioni del VIX su 624 settimane (gennaio 2015–dicembre 2026). Sull'intero campione la correlazione di Bitcoin è pari a +0,21 con il Nasdaq, −0,19 con ΔVIX e +0,09 con l'oro. La regressione congiunta spiega il 5,0% della varianza settimanale; condizionando sugli altri regressori, soltanto il Nasdaq conserva significatività con errori standard Newey–West. Le correlazioni sono prossime a zero prima del 2020 e materialmente più elevate successivamente, con valori massimi nel 2022 (Nasdaq +0,41; ΔVIX −0,41). Nelle settimane di ribasso di Bitcoin la correlazione con il Nasdaq è +0,25, mentre nelle settimane di rialzo è approssimativamente zero. Secondo i criteri di Baur e Lucey (2010), Bitcoin non soddisfa le definizioni di bene rifugio né, in senso stretto, di copertura azionaria. La correlazione debole con l'oro è incompatibile con una interpretazione letterale dell'ipotesi «oro digitale» a frequenza settimanale.

## 1. Introduzione e ipotesi

Tre ipotesi ricorrono nella letteratura e nel dibattito di mercato. La prima classifica Bitcoin come attività rischiosa assimilabile ai titoli tecnologici. La seconda lo assimila all'oro, in ragione dell'offerta programmata e dell'assenza di un emittente. La terza lo considera un bene rifugio, ossia un'attività con correlazione nulla o negativa rispetto alle azioni nelle fasi di stress. Le ipotesi non sono equivalenti e richiedono test distinti.

Baur e Lucey (2010) definiscono una copertura (*hedge*) come attività incorrelata o negativamente correlata in media, e un bene rifugio (*safe haven*) come attività incorrelata o negativamente correlata soltanto nei quantili estremi del mercato di riferimento. Ne consegue che una correlazione media positiva esclude la prima proprietà, mentre la seconda va valutata condizionando sulle code. Dyhrberg (2016) collocò Bitcoin tra oro e dollaro; la replica di Baur, Dimpfl e Kuck (2018) non confermò il risultato. Klein, Thu e Walther (2018) trovarono correlazione positiva con i mercati in ribasso, in direzione opposta all'oro. Corbet et al. (2018) documentarono isolamento relativo delle criptovalute. Il Fondo Monetario Internazionale (Adrian et al., 2022) stimò l'aumento della correlazione Bitcoin–S&P 500 da 0,01 nel 2017–19 a 0,36 nel 2020–21; Karau (2023) individuò una risposta da attività rischiosa alla stretta monetaria soltanto dal tardo 2020. Il presente studio estende il confronto a oro, Nasdaq e VIX su un campione che include il ciclo 2025–26, e sottopone le tre ipotesi a test congiunti, condizionali e di coda.

Lo studio si inserisce in una serie di analisi sulle determinanti macro-finanziarie di Bitcoin: [rendimenti obbligazionari decennali](https://digest.quantmarketsresearch.com/it/bitcoin-rendimenti-obbligazionari-tassi-reali-inflazione/), [scadenze più brevi](https://digest.quantmarketsresearch.com/it/bitcoin-rendimenti-scadenza-breve-quinquennale-breakeven/) e [volatilità](https://digest.quantmarketsresearch.com/it/what-is-volatility/).

## 2. Dati e metodo

I prezzi giornalieri di Bitcoin, oro, Nasdaq e VIX provengono da Yahoo Finance. La frequenza principale è settimanale, da venerdì a venerdì, in continuità con gli studi precedenti della serie: Bitcoin scambia senza interruzione, mentre oro, Nasdaq e VIX seguono il calendario dei mercati tradizionali; l'intervallo venerdì–venerdì allinea le finestre di calendario. I rendimenti sono logaritmici. Per il VIX, indice di volatilità implicita e non prezzo di un'attività, si utilizzano la variazione in punti (ΔVIX) e, come controllo, la variazione logaritmica.

Il campione comprende 624 osservazioni settimanali. La volatilità annualizzata stimata dai rendimenti settimanali è pari al 65,7% per Bitcoin, al 20,1% per il Nasdaq e al 16,3% per l'oro: le correlazioni vanno interpretate tenendo conto di questa eterogeneità di scala. Si stimano correlazioni di Pearson e Spearman, regressioni OLS univariate e congiunte con errori standard Newey–West (4 ritardi), correlazioni parziali, correlazioni mobili a 52 settimane e correlazioni condizionali per regime, segno del rendimento e code della distribuzione del Nasdaq. Robustezza: frequenze giornaliera e mensile, ancoraggio mercoledì–mercoledì, esclusione della settimana chiusa il 13 marzo 2020.

Come negli studi precedenti, l'oggetto stimato è la co-variazione dei rendimenti, non dei livelli. La correlazione tra logaritmo del prezzo di Bitcoin e logaritmo del Nasdaq è pari a +0,94 sull'intero campione e a −0,46 nel 2025–26; quella con il logaritmo dell'oro è +0,79 e −0,45 rispettivamente. Valori di tale ampiezza e instabilità riflettono tendenze comuni e inversioni di tendenza, non una relazione settimanale utilizzabile.

## 3. Risultati principali

| Coppia | Corr. settimanale | Corr. giornaliera | Corr. mensile |
|---|---:|---:|---:|
| Bitcoin–Nasdaq | +0,21 | +0,27 | +0,36 |
| Bitcoin–ΔVIX | −0,19 | −0,26 | −0,24 |
| Bitcoin–oro | +0,09 | +0,10 | +0,09 |
| Oro–Nasdaq | +0,15 | +0,08 | +0,08 |
| Oro–ΔVIX | −0,09 | −0,03 | −0,01 |
| Nasdaq–ΔVIX | −0,74 | −0,77 | −0,67 |

La correlazione Nasdaq–ΔVIX, pari a −0,74, conferma la coerenza interna dei dati: il VIX è costruito sulle opzioni dell'S&P 500 e si muove in direzione opposta alle azioni. Bitcoin si colloca sullo stesso asse di propensione al rischio, con intensità circa un quarto di quella azionaria in termini di correlazione. Il beta univariato rispetto al Nasdaq è 0,69: a una settimana Nasdaq del +1% si associa in media una settimana Bitcoin del +0,69%. Il beta rispetto a ΔVIX è −0,47% per punto di VIX. Il beta rispetto all'oro è 0,35, ma perde significatività con errori Newey–West (p = 0,12), nonostante il p-value convenzionale della correlazione sia 0,030: la volatilità addensata rende i p-value ordinari ottimisti.

Nella regressione congiunta Bitcoin ~ Nasdaq + oro + ΔVIX, R² è pari a 0,050. I coefficienti sono 0,49 per il Nasdaq (p = 0,027), 0,24 per l'oro (p = 0,24) e −0,18% per punto di VIX (p = 0,32). Le correlazioni parziali confermano: Nasdaq +0,10 (p = 0,011), oro +0,06 (p = 0,14), ΔVIX −0,05 (p = 0,22). L'interpretazione è meccanica prima che economica: Nasdaq e ΔVIX condividono la maggior parte della varianza rilevante (corr. −0,74), sicché condizionando sull'uno l'altro diventa ridondante. Il canale azionario e il canale volatilità implicita non sono due fattori indipendenti, ma due misurazioni dello stesso fattore di propensione al rischio. Resta il dato centrale: il 95% della varianza settimanale di Bitcoin non è spiegato da nessuno dei tre.

## 4. Regimi e instabilità temporale

| Regime | Nasdaq | Oro | ΔVIX |
|---|---:|---:|---:|
| pre-2020 | +0,06 | −0,02 | −0,05 |
| 2020–21 | +0,28 | +0,24 | −0,31 |
| 2022 | +0,41 | +0,13 | −0,41 |
| 2023–24 | +0,18 | +0,06 | −0,21 |
| 2025–26 | +0,36 | +0,15 | −0,25 |
| 2015–26 | +0,21 | +0,09 | −0,19 |

Prima del 2020 le tre correlazioni sono indistinguibili da zero, in linea con Corbet et al. (2018) e con la stima FMI per il 2017–19. La rottura avviene nel 2020–21 e raggiunge il massimo nel 2022, anno di stretta monetaria e ribasso congiunto di azioni e criptovalute. Nel 2023–24 le correlazioni si attenuano senza annullarsi; nel 2025–26 risalgono. La regressione congiunta per regime produce R² pari a 0,004 prima del 2020, 0,122 nel 2020–21, 0,202 nel 2022, 0,049 nel 2023–24 e 0,139 nel 2025–26. Nel 2025–26 il coefficiente del Nasdaq è 0,89 (p < 0,001): in quel sottocampione Bitcoin si comporta, in media condizionale, quasi come un titolo Nasdaq a beta unitario, pur con volatilità più che tripla.

Le correlazioni mobili a 52 settimane mostrano l'instabilità in forma continua. L'ultima lettura disponibile è +0,34 per il Nasdaq, +0,17 per l'oro e −0,24 per ΔVIX. Gli intervalli storici sono ampi: Nasdaq da −0,27 a +0,61, oro da −0,47 a +0,53, ΔVIX da −0,50 a +0,20. Una correlazione media su undici anni è pertanto una statistica descrittiva del campione, non un parametro strutturale. Le stime practitioner a finestra breve vanno lette in questa luce: Kaiko riportò una correlazione Bitcoin–Nasdaq 100 superiore al 70% nel settembre 2022 e circa il 19% nel novembre 2023; CoinDesk riportò nel maggio 2025 una correlazione a 30 giorni Bitcoin–oro pari a 0,70. Entrambe sono compatibili con le finestre mobili qui stimate e nessuna delle due descrive il comportamento medio.

## 5. Asimmetria e code

Il risultato condizionale più netto riguarda il segno del rendimento di Bitcoin. Nelle 287 settimane di ribasso, la correlazione con il Nasdaq è +0,25 e quella con ΔVIX −0,23. Nelle 337 settimane di rialzo, le stesse correlazioni sono rispettivamente −0,00 e +0,04. Il legame con l'asse di rischio è quindi concentrato nelle fasi negative: Bitcoin partecipa ai ribassi azionari in misura sistematica, mentre i rialzi sono in larga parte idiosincratici. Si tratta di un'asimmetria sfavorevole ai fini della diversificazione, perché la correlazione è più elevata precisamente negli stati in cui la diversificazione sarebbe richiesta.

Nelle 40 settimane con ΔVIX superiore a +5 punti, il rendimento medio è −4,2% per Bitcoin, −5,0% per il Nasdaq e −0,3% per l'oro. Nel decile peggiore delle settimane Nasdaq (63 osservazioni), Bitcoin registra in media −4,6% (mediana −2,4%) e l'oro −0,6%. Sulle code giornaliere, nel percentile peggiore del Nasdaq (31 giornate), il rendimento medio è −6,6% per Bitcoin e −0,5% per l'oro; nel 5% peggiore, −2,9% contro circa zero. Secondo i criteri di Baur e Lucey (2010), Bitcoin non è un bene rifugio rispetto alle azioni a nessuna delle soglie esaminate; l'oro, pur senza correlazione media negativa in questo campione, mostra rendimenti di coda prossimi a zero, coerenti con una funzione di copertura debole. Il confronto conferma Klein, Thu e Walther (2018) e contraddice l'estensione a Bitcoin delle proprietà empiriche dell'oro.

Un risultato secondario merita registrazione: all'interno del decile peggiore Nasdaq, la correlazione Bitcoin–oro sale a +0,37. Nelle settimane di stress azionario Bitcoin e oro tendono a muoversi insieme, ma entrambi in direzione prevalentemente negativa o nulla: co-variazione non equivale a protezione.

## 6. Confronto con la letteratura

I risultati convergono con la parte più replicata della letteratura. Primo, l'isolamento pre-2020 e la successiva integrazione nel fattore di rischio azionario sono documentati dal FMI (0,01 → 0,36), da Karau (2023) sul canale monetario e dalle stime practitioner di Kaiko e Fidelity Digital Assets; le stime qui ottenute (+0,06 pre-2020, +0,41 nel 2022, +0,36 nel 2025–26, frequenza settimanale) sono coerenti in segno, tempistica e ordine di grandezza, tenuto conto delle differenze di indice e finestra. Secondo, la correlazione Bitcoin–oro debole in media è il risultato prevalente: Franklin Templeton (2025) riporta valori a 90 giorni raramente superiori a 0,3 nel 2022–25; Kaiko stimò una media intorno al 12% nel 2023; la letteratura accademica più recente la descrive come prossima a zero. Il valore settimanale qui stimato, +0,09 sull'intero campione e +0,15 nel 2025–26, è coerente. Terzo, la relazione negativa tra rendimenti Bitcoin e variazioni del VIX è coerente con Jareño et al. (2020), che identificarono nel VIX il fattore più rilevante, con segno negativo nella maggior parte dei quantili.

Due distinzioni sono necessarie. La correlazione tra volatilità implicita di Bitcoin e VIX, riportata da CoinDesk a 0,88 su 90 giorni nel luglio 2025, è una correlazione volatilità–volatilità e non è confrontabile con la correlazione rendimento–ΔVIX qui stimata: confondere le due grandezze inverte l'interpretazione. Inoltre, le correlazioni tra livelli di prezzo talvolta citate nel dibattito pubblico sono escluse dall'analisi per le ragioni esposte nella sezione 2.

## 7. Robustezza e limiti

I segni sono stabili tra frequenze: giornaliera e mensile producono correlazioni più elevate in valore assoluto per Nasdaq e ΔVIX, come atteso se la co-variazione macro si accumula con l'orizzonte mentre il rumore idiosincratico si attenua. L'ancoraggio mercoledì–mercoledì rafforza le stime (Nasdaq +0,30, ΔVIX −0,28, oro +0,11), escludendo che il risultato dipenda dal giorno di chiusura. L'esclusione della settimana del crollo Covid riduce le correlazioni (Nasdaq +0,19, ΔVIX −0,15, oro +0,05) senza modificarne segno o ordinamento: una singola settimana contribuisce in misura apprezzabile, coerentemente con la concentrazione del legame nelle code.

I limiti sono quelli propri del disegno. Le correlazioni sono descrittive e non identificano causalità; un fattore comune di liquidità o di propensione al rischio può generare l'intera struttura osservata. I regimi sono definiti ex post e i sottocampioni annuali contengono 52 osservazioni, con intervalli di confidenza ampi. L'oro è rappresentato da un prezzo spot/futures di fonte commerciale, il Nasdaq dall'indice composito e non dal Nasdaq 100: confronti puntuali con stime basate su indici diversi richiedono cautela. Infine, la relazione stimata è lineare; le analisi condizionali indicano non linearità che modelli a soglia o quantile potrebbero caratterizzare in modo più completo.

## 8. Conclusioni

Su undici anni di dati settimanali, Bitcoin risulta correlato positivamente con il Nasdaq (+0,21), negativamente con le variazioni del VIX (−0,19) e debolmente con l'oro (+0,09). Il legame è assente prima del 2020, massimo nel 2022, e concentrato nelle settimane di ribasso. Nella regressione congiunta soltanto il canale azionario conserva significatività, e l'insieme dei tre fattori spiega il 5% della varianza settimanale. Bitcoin non soddisfa i criteri empirici di bene rifugio azionario; l'ipotesi «oro digitale», intesa come somiglianza di comportamento con l'oro a frequenza settimanale, non trova supporto. La classificazione più coerente con i dati è quella di attività rischiosa a elevata volatilità idiosincratica, la cui esposizione al fattore azionario è cresciuta dopo il 2020 e si manifesta soprattutto nelle fasi negative.

## Fonti

**Dati**

- [Yahoo Finance: Bitcoin in dollari](https://finance.yahoo.com/quote/BTC-USD/)
- [Yahoo Finance: oro](https://finance.yahoo.com/quote/GC=F/)
- [Yahoo Finance: Nasdaq Composite](https://finance.yahoo.com/quote/%5EIXIC/)
- [Yahoo Finance: VIX](https://finance.yahoo.com/quote/%5EVIX/)

**Ricerca accademica e istituzionale**

- [Baur e Lucey (2010), oro come copertura e bene rifugio](https://www.sciencedirect.com/science/article/abs/pii/S1544612310000797)
- [Dyhrberg (2016), Bitcoin tra oro e dollaro](https://econpapers.repec.org/article/eeefinlet/v_3a16_3ay_3a2016_3ai_3ac_3ap_3a139-144.htm)
- [Baur, Dimpfl e Kuck (2018), replica ed estensione](https://www.researchgate.net/publication/320578856_Bitcoin_Gold_and_the_US_dollar_-_A_Replication_and_Extension)
- [Klein, Thu e Walther (2018), Bitcoin non è un nuovo oro](https://econpapers.repec.org/article/eeefinana/v_3a59_3ay_3a2018_3ai_3ac_3ap_3a105-116.htm)
- [Corbet et al. (2018), isolamento delle criptovalute](https://www.smallake.kr/wp-content/uploads/2017/12/SSRN-id3070288.pdf)
- [Jareño et al. (2020), VIX e rendimenti Bitcoin](https://econpapers.repec.org/article/eeejrpoli/v_3a67_3ay_3a2020_3ai_3ac_3as0301420719309985.htm)
- [Fondo Monetario Internazionale (2022), sincronizzazione crypto-azioni](https://www.imf.org/en/blogs/articles/2022/01/11/crypto-prices-move-more-in-sync-with-stocks-posing-new-risks)
- [Karau (2023), politica monetaria e Bitcoin](https://econpapers.repec.org/article/eeejimfin/v_3a137_3ay_3a2023_3ai_3ac_3as0261560623000815.htm)

**Analisi di mercato**

- [Kaiko (2023), correlazioni mobili Bitcoin](https://www.kaiko.com/resources/solana-in-the-limelight)
- [Fidelity Digital Assets, 2024 Look Ahead](https://fidelitydigitalassets.com/sites/g/files/djuvja3256/files/acquiadam/1124759.1.0%20Fidelity%20Digital%20Assets%20-%202024%20Look%20Ahead-FINAL.pdf)
- [Franklin Templeton (2025), correlazione Bitcoin-oro](https://franklintempletonprod.widen.net/content/zhjnavimbc/original/BTC-to-Gold-Correlation.pdf?u=sx1rfp&download=true)
- [CoinDesk (2025), correlazione Bitcoin-oro a 30 giorni](https://www.coindesk.com/markets/2025/04/28/bitcoin-turns-positive-year-to-date-as-it-veers-toward-digital-gold-narrative)

**Studi correlati e dati replicabili**

- [Bitcoin e rendimenti obbligazionari: il decennale è il numero sbagliato da guardare](https://digest.quantmarketsresearch.com/it/bitcoin-rendimenti-obbligazionari-tassi-reali-inflazione/)
- [Bitcoin e rendimenti a scadenza breve: il quinquennale parla più forte del decennale](https://digest.quantmarketsresearch.com/it/bitcoin-rendimenti-scadenza-breve-quinquennale-breakeven/)
- [Che cos'è la volatilità](https://digest.quantmarketsresearch.com/it/what-is-volatility/)
- [Repository pubblico con dati e codice di questa ricerca](https://github.com/andreagalloni92/quant-markets-research-lab/tree/main/researches/bitcoin-gold-nasdaq-vix)

Dati, codice e grafici sono disponibili nel [repository pubblico](https://github.com/andreagalloni92/quant-markets-research-lab/tree/main/researches/bitcoin-gold-nasdaq-vix). [Iscriviti](https://digest.quantmarketsresearch.com/it/#/portal/signup) per ricevere un'email appena viene pubblicata una nuova ricerca quantitativa.
