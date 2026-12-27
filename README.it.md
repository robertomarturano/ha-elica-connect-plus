# Elica Connect Plus

Integrazione Home Assistant per le cappe **Elica Connect**, quelle comandate con l'app Elica Connect. Funziona attraverso il cloud Elica, con una propria libreria di collegamento.

🇬🇧 [English](README.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md)

> Verificata su: **Elica Illusion** (modello 8, codice prodotto PRF0172645B). Home Assistant 2026.1 o successivo.

## Cosa ci puoi fare

- Accendere la cappa quando il piano è acceso e aumentare la velocità con la qualità dell'aria
- Spegnerla da sola qualche minuto dopo la cottura
- Ricevere un avviso quando il filtro grassi va lavato
- Usare le luci della cappa come luci di cortesia la sera

## Entità

- **Ventola** — velocità con un nome (bassa, media, alta, intensiva, boost) e modalità automatica
- **Luce** — luminosità, bianco regolabile e cinque toni con un nome
- **Luce ambiente** — seconda luce, dove c'è
- **Timer** — minuti prima che la cappa si spenga
- **Filtro** — efficienza del filtro grassi
- **Qualità dell'aria** — da ottima a pessima, mentre la cappa la misura
- **Timer della velocità** — minuti prima che la cappa riduca una velocità intensiva
- **Velocità a parole** — facoltativa, per plance e voce
- **Collegamento** — se il cloud raggiunge la cappa; spento dopo 5 minuti di assenza
- **Filtro carbone, codice di guasto** — diagnostica, all'inizio disattivati

Lo stato arriva in tempo reale. Un comando si vede subito e viene ritirato, con una spiegazione, se il cloud lo rifiuta.

## Come arrivano i dati

I cambiamenti arrivano in un paio di secondi dal cloud Elica. Una lettura completa avviene ogni 5 minuti, oppure ogni 30 secondi quando mancano i messaggi in tempo reale.

## Cappe

Le installazioni nuove riconoscono da sole le funzioni dei modelli da 2 a 10. Solo il modello 8 è stato verificato su una cappa vera: gli altri seguono la descrizione del produttore. Per qualsiasi altra cappa funzionano ventola, luce e filtro; il resto si attiva con i codici trovati con [DISCOVERY.it.md](custom_components/elica_connect_plus/DISCOVERY.it.md).

## Installazione

1. HACS → ⋮ → *Repository personalizzati*: aggiungi questo repository come **Integrazione**
2. Installa **Elica Connect Plus** e riavvia Home Assistant
3. *Impostazioni → Dispositivi e servizi → Aggiungi integrazione*: scegli **Elica Connect Plus**
4. Inserisci l'account dell'app Elica Connect

Senza HACS, copia `custom_components/elica_connect_plus` nella cartella `custom_components` e riavvia. Per rimuoverla, elimina la voce in *Dispositivi e servizi*, poi la cartella o il download di HACS.

## Aggiornare dalla 1.0

Entità, nomi e opzioni restano uguali. Il riconoscimento dal modello è spento per le installazioni esistenti: si accende nelle opzioni. Per i cambi alle percentuali della ventola leggi le [note di versione](docs/releases/2.0.0-beta.1.md) (in inglese).

## Opzioni

| Opzione | A cosa serve |
|---|---|
| Riconosci le funzioni dal modello | Usa le velocità e le funzioni del modello. Possono comparire entità nuove e le cappe a quattro velocità cambiano percentuali. Solo il modello 8 (Illusion) è stato verificato. |
| Discovery: scrivi i codici nel log | Ogni cambiamento viene scritto con il prefisso 🔍 DISCOVERY. Spegnilo quando hai finito: il log cresce in fretta. |
| Codice della qualità dell'aria | Illusion: 112. |
| Valore del codice 64 in automatico | Aggiunge il preset auto alla ventola. Illusion: 16. |
| Codice del colore della luce | Regola il bianco della luce principale, da caldo a freddo. Illusion: 97. |
| Codice della luce ambiente | Aggiunge una seconda luce. Illusion: 100. |
| Codice del colore della luce ambiente | Solo se la luce ambiente può cambiare bianco; Illusion non può. |
| Codice del timer di spegnimento | Illusion: 432. |
| Codice del timer della velocità | Minuti prima che la cappa riduca da sola una velocità intensiva. Illusion: 69. |
| Aggiungi un sensore con la velocità a parole | Utile per plance e messaggi vocali. |
| Minuti fra due letture | Da 1 a 60. I messaggi in tempo reale arrivano comunque: questo è solo un controllo. |
| Tieni sveglia la cappa | A ogni lettura ripete alla cappa la luminosità attuale. Solo per cappe che lasciano il Wi-Fi. |
| Server dei messaggi in tempo reale | Cambialo solo se Elica lo sposta. |
| Porta dei messaggi in tempo reale | Di norma 8883, sempre cifrata. |

## Limiti

La cappa non ha un controllo locale: senza internet, o senza il cloud Elica, non si può leggere né comandare. Non sono disponibili il reset dei filtri, i preset dell'app e le statistiche. L'integrazione e l'app Elica usano lo stesso utente del cloud: potrebbero scollegarsi a vicenda per un momento dai messaggi in tempo reale. Non è stato osservato.

## Se qualcosa non funziona

- **Le entità non sono disponibili.** Il cloud Elica non risponde. Controlla che l'app funzioni, poi aspetta: l'integrazione riprova da sola.
- **Home Assistant chiede di accedere di nuovo.** La password è cambiata. Inserisci quella nuova nell'avviso, oppure usa *Riconfigura*.
- **Il sensore di collegamento è spento.** La cappa non raggiunge il cloud. Controlla il suo Wi-Fi; se non torna, togli la corrente per un minuto.
- **Un comando torna indietro dopo poco.** Il cloud l'ha rifiutato o la cappa non l'ha confermato entro 40 secondi. Il messaggio spiega il motivo.
- **La qualità dell'aria non è disponibile.** La cappa la pubblica solo mentre la misura, di solito in automatico.

## Guide

- [Automazioni](docs/automations.md)
- [Plancia](docs/dashboard.md)
- [Alexa](docs/alexa.md)
- [Compatibilità](docs/COMPATIBILITY.md)
- [Difetti noti](docs/releases/KNOWN_BUGS.md)

## Sviluppo

Le pull request vanno su `beta`: vedi [CONTRIBUTING.md](CONTRIBUTING.md). GitHub esegue HACS, Hassfest e Ruff; il manutentore esegue i test completi prima di ogni pubblicazione. Licenza: [MIT](LICENSE).

## Disclaimer

**Elica Connect Plus è un progetto indipendente e non ufficiale. Non è
affiliato, autorizzato né approvato da Elica S.p.A.**, fornitrice del sistema
Elica Connect e del relativo ecosistema. "Elica", "Elica Connect" e tutti i
nomi, marchi e loghi correlati sono marchi di Elica S.p.A. o dei rispettivi
proprietari, qui utilizzati a soli fini identificativi. Questa integrazione
si basa su un'interfaccia ricavata per reverse engineering e non documentata,
che può cambiare o smettere di funzionare in qualsiasi momento.

Il software è fornito "così com'è", senza garanzie di alcun tipo. Gli autori
e i contributori non si assumono **alcuna responsabilità** per danni ad
apparecchiature o cose, malfunzionamenti, perdita di dati, interruzioni del
servizio o problemi con l'account derivanti dal suo utilizzo. **L'uso è
interamente a proprio rischio.**

Vedi [DISCLAIMER.md](DISCLAIMER.md) per il testo completo (disponibile in
English, Italiano, Deutsch, Español e Français).
