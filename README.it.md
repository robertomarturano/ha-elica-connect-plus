# Elica Connect Plus

Integrazione di Home Assistant per le cappe **Elica Connect** di [Elica](https://www.elica.com), cioè quelle che si comandano con l'app Elica Connect. Funziona tramite il cloud Elica e usa una libreria sviluppata appositamente per questo progetto.

![](docs/images/flags/gb.svg) [English](README.md) · ![](docs/images/flags/de.svg) [Deutsch](README.de.md) · ![](docs/images/flags/es.svg) [Español](README.es.md) · ![](docs/images/flags/fr.svg) [Français](README.fr.md) · ![](docs/images/flags/nl.svg) [Nederlands](README.nl.md) · ![](docs/images/flags/pt.svg) [Português](README.pt.md)

> Provata su: **Elica Illusion** (modello 7, codice prodotto PRF0172645B). La pagina [Compatibilità](docs/guides/compatibility.it.md) dice che cosa è stato verificato con questa versione e che cosa no.

<!-- index:start -->
**Indice**

1. [Versioni di Home Assistant](#versioni-di-home-assistant)
2. [Cosa ci puoi fare](#cosa-ci-puoi-fare)
3. [Entità](#entità)
4. [Come arrivano i dati](#come-arrivano-i-dati)
5. [Cappe](#cappe)
6. [Installazione](#installazione)
7. [Rimozione](#rimozione)
8. [Aggiornare dalla 1.0](#aggiornare-dalla-10)
9. [Opzioni](#opzioni)
10. [Limiti](#limiti)
11. [Se qualcosa non funziona](#se-qualcosa-non-funziona)
12. [Guide](#guide)
13. [Sviluppo](#sviluppo)
14. [Licenza](#licenza)
15. [Ringraziamenti](#ringraziamenti)
16. [Disclaimer](#disclaimer)
<!-- index:end -->

## Versioni di Home Assistant

| Versione | Home Assistant |
|---|---|
| Minima | **2026.7.0** |
| Provata fino alla | **2026.12** |

Ogni versione dell'integrazione viene provata su tutte le versioni mensili di Home Assistant comprese tra queste due.

## Cosa ci puoi fare

- Accendere la cappa quando il piano cottura è in funzione e aumentare la velocità in base alla qualità dell'aria
- Spegnerla automaticamente qualche minuto dopo la fine della cottura
- Ricevere una notifica quando è ora di lavare il filtro antigrasso
- Usare le luci della cappa come luci di cortesia la sera

## Entità

- **Ventola**, che prende il nome della cappa — velocità predefinite (bassa, media, alta, intensiva, boost) e modalità automatica
- **Luce** — luminosità, bianco regolabile e cinque tonalità predefinite
- **Luce ambiente** — la seconda luce, sulle cappe che ce l'hanno
- **Luminosità della luce** — la percentuale, mentre la luce è accesa; a luce spenta il valore è sconosciuto
- **Tonalità della luce** — mentre la luce è accesa, il nome e la temperatura in kelvin, per esempio *Calda (3650 K)*; solo con il bianco regolabile
- **Timer** — i minuti che mancano allo spegnimento della cappa
- **Fine timer** — l'ora in cui il timer spegne il motore
- **Filtro** — l'efficienza del filtro antigrasso
- **Qualità dell'aria** — da ottima a pessima, mentre la cappa la misura
- **Timer della velocità** — i minuti che mancano prima che la cappa riduca una velocità intensiva
- **Velocità** — il nome della velocità; è un sensore facoltativo, utile per le plance e gli annunci vocali
- **Collegamento** — indica se la cappa è connessa al cloud; dopo 5 minuti senza contatto passa a *Disconnesso* e le altre entità, tranne il filtro, diventano non disponibili
- **Codice di guasto** e **Filtro al carbone** — entità di diagnostica, disabilitate per impostazione predefinita
- **Aggiornamento Elica Connect Plus** — avvisa quando esce una versione nuova, se hai copiato i file a mano; con il Marketplace o HACS non c'è

Lo stato si aggiorna in tempo reale. L'effetto di un comando si vede subito; se il cloud lo rifiuta, Home Assistant ripristina lo stato precedente e un messaggio spiega il motivo.

## Come arrivano i dati

I cambiamenti arrivano dal cloud Elica di solito entro una ventina di secondi, a volte più tardi. L'integrazione legge inoltre lo stato completo ogni 5 minuti, oppure ogni 30 secondi quando gli aggiornamenti in tempo reale non sono disponibili.

## Cappe

Le nuove installazioni riconoscono automaticamente le funzioni dei modelli da 1 a 9. Solo il modello 7 è stato verificato su una cappa vera; per gli altri ci si basa sulle specifiche del produttore. Con qualsiasi altra cappa funzionano la ventola, la luce e il filtro. Le altre funzioni si attivano inserendo i codici, che puoi trovare seguendo la guida [DISCOVERY.it.md](custom_components/elica_connect_plus/DISCOVERY.it.md).

L'integrazione non supporta le cappe che non funzionano con l'app Elica Connect né il purificatore d'aria Snap, che usa codici diversi.

## Installazione

Prima di iniziare installa l'app Elica Connect, crea un account e aggiungi la cappa, che deve già funzionare nell'app.

Home Assistant può rilevare automaticamente la cappa nella rete domestica e proporla in *Impostazioni → Dispositivi e servizi*. In questo caso devi inserire solo i dati dell'account. Il rilevamento funziona per la prima cappa, se il suo nome di rete inizia con `elccore`, come quello della Illusion.

1. Da Home Assistant 2026.11: *Impostazioni → Marketplace → Aggiungi dal collegamento*, poi inserisci `https://github.com/robertomarturano/ha-elica-connect-plus`. Prima della 2026.11: HACS → ⋮ → *Archivi digitali personalizzati*, aggiungi lo stesso indirizzo come **Integrazione**
2. Installa **Elica Connect Plus**, riavvia Home Assistant e ricarica la pagina
3. *Impostazioni → Dispositivi e servizi → Aggiungi integrazione*: scegli **Elica Connect Plus**
4. **Indirizzo email**: quello che usi nell'app Elica Connect
5. **Password**: la password dello stesso account
6. **Cappa**: ti viene chiesta solo se all'account sono associate più cappe; le altre si aggiungono in seguito, una alla volta

[![Aggiungi l'integrazione](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=elica_connect_plus)

Senza Marketplace né HACS, copia `custom_components/elica_connect_plus` nella cartella `custom_components` e riavvia Home Assistant.

**Perché un account GitHub:** questa integrazione si aggiunge dal suo indirizzo, quindi Home Assistant chiede a GitHub se c'è una versione nuova. Colleghi il tuo account gratuito una volta sola, e Home Assistant legge solo informazioni pubbliche. Se lo scolleghi, l'integrazione continua a funzionare, ma non ricevi più gli avvisi di aggiornamento. Se copi i file a mano l'account non serve: è l'integrazione stessa a cercare una versione nuova una volta al giorno e ogni volta che controlli gli aggiornamenti, e puoi disattivare questo controllo nelle [opzioni](#opzioni).

## Rimozione

Elimina la voce dell'integrazione in *Impostazioni → Dispositivi e servizi*, poi rimuovi l'integrazione dal Marketplace o da HACS, oppure la sua cartella se l'hai copiata a mano, e riavvia Home Assistant. Nell'app e sulla cappa non resta nulla da rimuovere.

## Aggiornare dalla 1.0

**La versione 1.0.0 sarà rimossa alla pubblicazione della 2.0.0.** Non sarà più possibile scaricarla. Dove è già installata continua a funzionare, ma non riceverà correzioni: aggiorna appena esce la 2.0.0.

Le entità e i loro ID non cambiano; la ventola ora prende il nome della cappa. Nelle installazioni esistenti il riconoscimento in base al modello è disattivato e si può attivare nelle opzioni. Per sapere come cambiano le percentuali della ventola leggi le [note di versione](docs/releases/2.0.0-beta.13.md) (in inglese).

## Opzioni

Le opzioni si trovano in *Impostazioni → Dispositivi e servizi → Elica Connect Plus → Configura* e sono divise in sei pagine. Ogni pagina salva solo le proprie opzioni.

### Funzioni della cappa

| Opzione | A cosa serve |
|---|---|
| Riconosci le funzioni in base al modello | Usa le velocità e le funzioni previste per il modello. Possono comparire nuove entità e, sulle cappe a quattro velocità, cambiano le percentuali. Solo il modello 7 (Illusion) è stato verificato. |
| Aggiungi un sensore con il nome della velocità | È utile per le plance e gli annunci vocali. |

### Codici delle funzioni

| Opzione | A cosa serve |
|---|---|
| Codice della qualità dell'aria | Illusion: 112. |
| Valore del codice 64 per la modalità automatica | Aggiunge la modalità automatica alla ventola. Illusion: 16. |
| Codice della tonalità della luce principale | Permette di regolare la luce principale dal bianco caldo al bianco freddo. Illusion: 97. |
| Codice della luce ambiente | Aggiunge una seconda luce. Illusion: 100. |
| Codice della tonalità della luce ambiente | Serve solo se la tonalità della luce ambiente è regolabile; su Illusion non lo è. |
| Codice del timer di spegnimento | Illusion: 432. |
| Codice del timer della velocità | Indica i minuti che mancano prima che la cappa riduca automaticamente una velocità intensiva. Illusion: 69. |

### Connessione

| Opzione | A cosa serve |
|---|---|
| Server degli aggiornamenti in tempo reale | Modificalo solo se Elica cambia server. |
| Porta degli aggiornamenti in tempo reale | Di norma è la 8883. La connessione è sempre cifrata. |

### Lingua

| Opzione | A cosa serve |
|---|---|
| Lingua dell'integrazione | Lingua di nomi, stati e messaggi. |

### Nuove versioni dell'integrazione

| Opzione | A cosa serve |
|---|---|
| Verifica aggiornamenti automaticamente | Per chi ha copiato i file a mano: una volta al giorno, e ogni volta che controlli gli aggiornamenti, Home Assistant chiede a GitHub se c'è una versione nuova e la mostra in Impostazioni → Sistema → Aggiornamenti. Non viene scaricato né installato nulla. Con il Marketplace o HACS, che avvisano già, non fa nulla. |

### Supporto e discovery

Con *Segnala un problema* descrivi che cosa è successo, leggi e scarichi un file con i dati tecnici e apri su GitHub la segnalazione già compilata. L'integrazione non invia nulla: sei tu ad allegare il file e a inviare la segnalazione, con il tuo account GitHub.

| Opzione | A cosa serve |
|---|---|
| Ricerca dei codici: scrivili nel registro | Ogni cambiamento viene scritto nel registro con il prefisso 🔍 DISCOVERY. Disattiva l'opzione quando hai finito, perché il registro cresce in fretta. |

## Limiti

La cappa non ha un controllo locale: senza internet, o se il cloud Elica non funziona, non è possibile leggerne lo stato né comandarla. L'integrazione non permette di azzerare i filtri e non offre i programmi predefiniti dell'app né le statistiche. L'integrazione e l'app Elica usano lo stesso utente del cloud, perciò ciascuna potrebbe interrompere per un momento gli aggiornamenti in tempo reale dell'altra; finora non lo abbiamo mai osservato.

## Se qualcosa non funziona

- **Le entità non sono disponibili.** Da almeno 5 minuti il cloud Elica non risponde, oppure la cappa non è connessa al cloud: controlla il sensore di collegamento. Verifica che l'app funzioni, poi attendi: l'integrazione riprova automaticamente.
- **Home Assistant chiede di accedere di nuovo.** La password è cambiata. Inserisci quella nuova quando Home Assistant te la chiede, oppure usa *Riconfigura*.
- **Il sensore di collegamento indica *Disconnesso*.** La cappa non è connessa al cloud. Controlla la connessione Wi-Fi della cappa; se non si ripristina, togli corrente alla cappa per un minuto.
- **Dopo un comando la cappa torna allo stato precedente.** Il cloud ha rifiutato il comando, oppure la cappa non lo ha eseguito. Se il comando è stato rifiutato, un messaggio di errore spiega il motivo. Negli altri casi Home Assistant mostra il valore che hai scelto finché la cappa non comunica il suo stato, al massimo per tre minuti e mezzo: se il comando è andato perso, o la cappa non è riuscita a comunicarlo, torna lo stato precedente e ti avvisa una notifica di Home Assistant, che scompare se la conferma arriva più tardi. Se la cappa si sta ricollegando al cloud, il comando la aspetta per un massimo di 30 secondi e, se il cloud lo rifiuta perché non raggiunge la cappa, viene inviato di nuovo una sola volta quando la cappa è tornata. Un comando accettato dal cloud non viene mai ripetuto.
- **Il sensore della qualità dell'aria indica *Sconosciuto*.** La cappa comunica questo valore solo mentre lo misura, di solito in modalità automatica.
- **Il problema rimane.** Segnalalo da *Impostazioni → Dispositivi e servizi → Elica Connect Plus → Configura → Supporto e discovery → Segnala un problema*.

## Guide

- [Tutti i documenti](docs/README.it.md)
- [Automazioni](docs/guides/automations.it.md)
- [Plancia](docs/guides/dashboard.it.md)
- [Alexa](docs/guides/alexa.it.md)
- [Timer](docs/guides/timer.it.md)
- [Compatibilità](docs/guides/compatibility.it.md)
- [Difetti noti](docs/releases/known-bugs.md)

## Sviluppo

Le pull request vanno aperte sul ramo `beta`, come spiega [CONTRIBUTING.md](CONTRIBUTING.md). GitHub esegue HACS, Hassfest e Ruff; il manutentore esegue i test completi prima di ogni pubblicazione.

## Licenza

Uso gratuito per scopi non commerciali, anche per modificarla e condividerla, secondo la [PolyForm Noncommercial License 1.0.0](LICENSE). Per l'uso commerciale serve il permesso scritto dell'autore, Roberto Marturano.

## Ringraziamenti

Agli autori di [paho-mqtt](https://github.com/eclipse-paho/paho.mqtt.python) (licenza EPL 2.0 o BSD a 3 clausole), la libreria con cui questa integrazione riceve gli aggiornamenti in tempo reale. È un progetto separato: i problemi di questa integrazione si segnalano qui, non lì.

## Disclaimer

**Elica Connect Plus è un progetto personale e non ufficiale. Non è affiliato, autorizzato né approvato da Elica S.p.A.**, e nemmeno da Home Assistant. I nomi e i loghi citati appartengono ai rispettivi proprietari. L'integrazione usa un'interfaccia che Elica non documenta pubblicamente: può cambiare o smettere di funzionare in qualsiasi momento.

Il software è fornito «così com'è», senza garanzie. Nella misura massima consentita dalla legge, l'autore e chi contribuisce non rispondono dei danni derivanti dall'uso.

Il testo completo è in [DISCLAIMER.md](DISCLAIMER.md), in sette lingue.
