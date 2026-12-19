# Bitcoin e rendimenti a scadenza breve: il quinquennale parla più forte del decennale

*Bozza per revisione — non pubblicata.*

Nel [nostro studio precedente](https://digest.quantmarketsresearch.com/it/bitcoin-rendimenti-obbligazionari-tassi-reali-inflazione/) abbiamo scoperto una cosa che ci ha sorpreso: Bitcoin non guarda il decennale nominale, guarda i suoi "due pezzi", tasso reale e attese di inflazione, con segni opposti. Onestamente noi ci aspettavamo un numero piccolo... Ma non così piccolo, e soprattutto non ci aspettavamo che scomponendo il rendimento uscisse un segnale vero.

Questa volta ci siamo fatti la domanda successiva: e se guardassimo scadenze più brevi? Il quinquennale, il biennale? In letteratura, Smales (2024) aveva trovato il legame con le attese di inflazione solo sulle scadenze corte. Poteva smentirci o darci ragione. Il concetto è sempre lo stesso: meglio venire eventualmente sorpresi o smentiti dai risultati piuttosto che torturare i numeri finché non dicono la verità...

Risposta breve: **il quinquennale parla più forte del decennale**, su entrambi i pezzi. E il nominale resta zero a ogni scadenza.

## I Nostri Risultati in Sintesi:

- **Nominale, nessuna relazione. A nessuna scadenza.** Biennale corr. +0,01, quinquennale +0,01, decennale +0,02. Zero, zero, zero.
- **Tasso reale quinquennale, legame più forte.** Corr. −0,13 settimanale contro −0,09 del decennale: circa −1,03% ogni +10 punti base.
- **Attese di inflazione a cinque anni, il segnale più forte di tutti.** Corr. +0,20, beta +2,10% ogni +10 punti base, R² = 0,039.
- **Insieme spiegano poco, ma più del decennale.** 4,4% della varianza settimanale contro 3,5%; il resto è umore del mercato, flussi, notizie del settore.
- **Le attese lontane contano meno.** Il breakeven forward 5 anni su 5 anni: corr. +0,09. L'azione è nelle attese vicine, non in quelle lontane.

## Prima i termini, con i numeri di oggi

Il quinquennale nominale rende circa il 4,8%, il reale circa il 2,7%, la differenza — l'**inflazione di pareggio** (*breakeven*) a cinque anni — circa 2,1%: i conti tornano, è aritmetica prima ancora che teoria, esattamente come per il decennale. Il biennale rende il 4,8%, ma attenzione: **non esiste un tasso reale biennale** a scadenza costante, i TIPS reali partono da cinque anni. Quindi il biennale lo possiamo guardare solo intero, senza scomporlo. È un limite dei dati, lo diciamo subito.

Gli strumenti sono gli stessi dello studio precedente: **correlazione** da −1 a +1, **beta** quanto si muove in media Bitcoin, **punti base**, **R²**, **p-value**. NOTA: p-value: significativo non è importante.

## Dati e metodo

Stesso metodo, stessa onestà. Rendimenti settimanali logaritmici di Bitcoin, venerdì su venerdì, contro variazioni dei rendimenti: **rendimenti contro variazioni**, mai livelli contro livelli. 624 settimane, gennaio 2015–dicembre 2026.

I rendimenti vengono dalle curve ufficiali del Tesoro americano (nominale 2, 5, 10 anni; reale 5, 10 anni). Li abbiamo confrontati con le serie FRED dello studio precedente: differenza media circa zero punti base, variazioni identiche. I breakeven li calcoliamo noi, nominale meno reale: è la loro definizione. Il forward 5 anni su 5 anni è un'approssimazione dai rendimenti par, lo dichiariamo.

Avvertenze: le correlazioni descrivono, non dimostrano cause; i p-value esagerano la significatività quando la volatilità si addensa — questa volta però abbiamo calcolato anche i p-value "onesti" (Newey-West): il quinquennale resta significativo su entrambi i pezzi, il tasso reale decennale no.

## Il risultato: zero ovunque, segnale più forte a cinque anni

Nominale: corr. +0,01 biennale, +0,01 quinquennale, +0,02 decennale. La storia "rendimenti in salita, Bitcoin in calo" non trova appigli a nessuna scadenza della curva.

Scomponendo il quinquennale, il quadro si rafforza rispetto al decennale. Reale: corr. −0,13 settimanale (p = 0,001; p onesto 0,027), corr. −0,25 mensile, beta −1,03% ogni +10 punti base. Breakeven: corr. +0,20 settimanale (p < 0,001; p onesto 0,001), corr. +0,32 mensile, beta +2,10% ogni +10 punti base, R² = 0,039. Una verifica di onestà, la stessa dell'altra volta: togliendo la sola settimana del crollo Covid, quella chiusa il 13 marzo 2020, la correlazione scende a +0,14 e il beta a +1,56%. Il segnale resta, ma quell'unica settimana lo rafforza — chi replicasse i dati lo vedrebbe subito.

Insieme nella stessa regressione: −0,57% ogni +10 punti base reali, +1,84% ogni +10 di breakeven, R² complessivo 0,044. E quando mettiamo breakeven quinquennale e decennale a competere nella stessa regressione, vince il quinquennale: +2,42% e significativo, decennale −0,45% e niente. Gran parte del segnale decennale era il pezzo a cinque anni che ci stava dentro.

L'intuizione è la stessa dello studio precedente, con un'aggiunta: le attese di inflazione che contano per Bitcoin sono quelle dei prossimi anni, non quelle del prossimo decennio. Il forward lontano, corr. +0,09, è il più debole della famiglia. Ha senso: Bitcoin vive di umore del mercato e di condizioni finanziarie vicine, non di previsioni sul 2035.

## I regimi: la stessa biografia

Prima del 2020, niente: breakeven quinquennale corr. +0,05. Nel 2020–21 il segnale nasce, più forte che sul decennale: breakeven +0,39, reale −0,36. Nel 2022 breakeven +0,37. Nel 2023–24 dorme: +0,05, era degli ETF e dell'halving. Nel 2025–26 torna: +0,25, anche se in quest'ultimo periodo il decennale, +0,29, legge un po' più forte — e nella finestra mobile a 52 settimane di oggi il breakeven decennale è a +0,40 contro +0,29 del quinquennale. Prima controprova: chi dicesse "il quinquennale vince sempre" verrebbe smentito dai dati recenti. Vince in media su undici anni, non in ogni finestra.

Sui giornalieri schema identico ma più debole, sui mensili più forte; rifacendo tutto mercoledì su mercoledì i segni restano. Non è un artefatto del venerdì.

## E Smales? Metà ragione, metà no

Smales trovava il legame solo sulle attese a breve termine **e** solo con attese sotto il 2%. La prima metà la confermiamo: cinque anni batte dieci, e il forward lontano è debole. La seconda metà no: nei nostri dati il breakeven quinquennale correla +0,19 quando le attese sono sotto il 2% e +0,20 quando sono sopra. O le condizioni sono cambiate dopo il 2022, o i suoi controlli statistici assorbono la componente di propensione al rischio che la nostra correlazione grezza attribuisce alle attese. Lo diciamo chiaramente: parte di quel +0,20 potrebbe essere umore del mercato travestito.

## Conclusione: guardate lo spread a cinque anni

Se dovete guardare un solo numero, guardate lo spread nominale−reale a cinque anni, non il decennale e nemmeno il breakeven decennale. Ma sappiate che è una bussola, non un oracolo: spiega il 4% circa dei movimenti settimanali, dorme per anni interi, e conta quando si muove per le attese.

Dati, codice e grafici sono nel nostro [repository pubblico](https://github.com/andreagalloni92/quant-markets-research-lab/tree/main/researches/bitcoin-short-maturities), insieme allo [studio precedente sul decennale](https://github.com/andreagalloni92/quant-markets-research-lab/tree/main/researches/bitcoin-bond-yields). Provate a smentirci: è così che la ricerca migliora. Iscrivetevi per ricevere un'email appena pubblichiamo una nuova ricerca quantitativa.
