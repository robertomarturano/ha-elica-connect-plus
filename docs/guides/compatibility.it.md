# Compatibilità

![](../images/flags/gb.svg) [English](compatibility.md) · ![](../images/flags/de.svg) [Deutsch](compatibility.de.md) · ![](../images/flags/es.svg) [Español](compatibility.es.md) · ![](../images/flags/fr.svg) [Français](compatibility.fr.md) · ![](../images/flags/nl.svg) [Nederlands](compatibility.nl.md) · ![](../images/flags/pt.svg) [Português](compatibility.pt.md)

Questa pagina elenca le versioni di Home Assistant e le cappe con cui funziona l'integrazione, e spiega come sono state verificate.

## Home Assistant

L'integrazione funziona dalla versione 2026.7 alla versione stabile corrente. La versione minima aumenta solo in seguito a una [decisione documentata](../decisions/ADR-0007-minimum-2026-7.md) (in inglese).

| Home Assistant | Verifica |
|---|---|
| Dalla 2026.7 alla 2026.11 | Tutti i test e importazione di ogni modulo |
| 2026.12 | Tutti i test, controllo rigoroso dei tipi, importazione di ogni modulo e prova su una cappa vera |

Versioni controllate: 2026.7, 2026.8, 2026.9, 2026.10, 2026.11, 2026.12.

Per Home Assistant dalla 2024.11 alla 2026.6 c'è la versione 1.0.0, senza correzioni, fino alla pubblicazione della 2.0.0: poi sarà rimossa.

## Cosa è stato provato su una cappa vera

Le prove si svolgono su una Elica Illusion con Home Assistant 2026.12.3, dal 27 dicembre 2026.

| Funzione | Stato |
|---|---|
| Accesso, letture periodiche e aggiornamenti in tempo reale | verificati |
| Comandi, ultima prova completa con la versione 2.0.0-beta.8 | velocità, modalità automatica, luce e tonalità eseguite e confermate dalla cappa, di solito in 10-45 secondi, a volte dopo più di due minuti; un comando inviato mentre la cappa si ricollega può andare perso o essere rifiutato, e Home Assistant lo segnala |
| Timer di spegnimento | funziona se il motore è già acceso e può finire circa un minuto prima; resta attivo quando si sceglie una nuova velocità da Home Assistant. Un timer impostato a motore spento viene azzerato dalla cappa quando il motore parte, quindi l'integrazione lo rifiuta |
| Rilevamento nella rete domestica | non provato: la cappa era già configurata |

## Cappe

Il numero del modello è il valore `index` che si trova sotto `model` nella diagnostica. Solo il modello 7 è stato verificato; per gli altri ci si basa sulle specifiche del produttore.

| Modello | Velocità | Bianco regolabile | Luce ambiente | Qualità dell'aria | Modalità automatica | Timer |
|---|---|---|---|---|---|---|
| 1 | 4 | sì | no | no | no | no |
| 2 | 5 | no | no | no | no | no |
| 3 | 5 | no | no | no | no | no |
| 4 | 5 | sì | sì | no | no | no |
| 5 | 5 | sì | sì | no | no | no |
| 6 | 5 | sì | no | no | no | no |
| **7**, Illusion | 5 | sì | sì | sì | sì | sì |
| 8 | 4 | no | no | no | no | no |
| 9 | 4 | no | no | no | no | no |

«No» significa che l'integrazione non attiva automaticamente quella funzione. Se la tua cappa ce l'ha, trova il codice con la [guida alla ricerca dei codici](../../custom_components/elica_connect_plus/DISCOVERY.it.md), inseriscilo nelle opzioni e faccelo sapere.

L'integrazione non supporta le cappe che non funzionano con l'app Elica Connect né il purificatore d'aria Snap.

## Uso con app, telecomando e altre cappe

| Cosa | Note |
|---|---|
| App Elica Connect | si può usare insieme all'integrazione. Entrambe usano lo stesso utente del cloud, perciò ciascuna potrebbe interrompere per un momento gli aggiornamenti in tempo reale dell'altra; finora non lo abbiamo mai osservato |
| Telecomando e tasti della cappa | funzionano sempre, e le modifiche fatte da lì compaiono in Home Assistant |
| Più di una cappa | ogni cappa ha la propria voce nell'integrazione; dalla seconda in poi le cappe si aggiungono a mano |
| Alexa, plance, automazioni | consulta le [guide](../README.it.md) |

## Rete

La cappa ha bisogno del Wi-Fi e di internet, perché non ha un controllo locale. Home Assistant deve raggiungere `cloudprod.elica.com` sulla porta 443 e `cloudprodmqtt.elica.com` sulla porta 8883. Se la porta 8883 è bloccata funziona comunque tutto, ma Home Assistant legge i cambiamenti solo ogni 30 secondi.

## Lingue

Interfaccia, README e guide sono in inglese, italiano, tedesco, spagnolo, francese, olandese e portoghese europeo. Tedesco, spagnolo, francese, olandese e portoghese non sono stati riletti da un madrelingua: le correzioni sono benvenute.
