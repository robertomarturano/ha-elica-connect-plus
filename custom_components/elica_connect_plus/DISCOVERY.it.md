# Trovare i codici di una cappa

![](../../docs/images/flags/gb.svg) [English](DISCOVERY.md) · ![](../../docs/images/flags/de.svg) [Deutsch](DISCOVERY.de.md) · ![](../../docs/images/flags/es.svg) [Español](DISCOVERY.es.md) · ![](../../docs/images/flags/fr.svg) [Français](DISCOVERY.fr.md) · ![](../../docs/images/flags/nl.svg) [Nederlands](DISCOVERY.nl.md) · ![](../../docs/images/flags/pt.svg) [Português](DISCOVERY.pt.md)

Ogni funzione di una cappa Elica è identificata da un numero, il codice, a cui corrisponde un valore. L'integrazione conosce già i modelli da 1 a 9. Se hai un'altra cappa, o vuoi attivare una funzione a mano, ti basta trovare il codice una volta e inserirlo nelle opzioni.

## Codici noti

| Codice | Significato | Valori |
|---|---|---|
| 5 | guasti | 0–255 |
| 6 | guasti del pannello comandi | 0–255 |
| 11 | tipo di piano cottura | 0–3 |
| 45 | calibrazione del sensore | 0–255 |
| 48 | profilo del motore | 0–2 |
| 53 | attuatore | 0–4 |
| 64 | modalità della ventola | 1 manuale; 4, 5 e 8 boost; 16, 20 e 24 automatica; 129 spegnimento ritardato |
| 68 | primo timer della ventola | minuti |
| 69 | timer della velocità | minuti: 15 alla velocità 4, 5 alla velocità 5 |
| 70 | modalità della luce | 0 manuale, 1 automatica |
| 71 | comando a distanza | 0/1 |
| 72 | comandi a distanza abilitati | 0/1 |
| 80 | stile del pannello comandi, solo sul modello 6 | non descritti |
| 96 | luce principale | 0–100 |
| 97 | tonalità della luce principale | da 0 (calda) a 100 (fredda) |
| 100 | luce ambiente | 0–100 |
| 101 | tonalità della luce ambiente | 0–100 |
| 110 | velocità della ventola | 0–5 |
| 112 | qualità dell'aria | da 1 (ottima) a 5 (pessima) |
| 128, 129, 130 | livello del filtro antigrasso, del filtro al carbone e del filtro ausiliario | 0–100 |
| 131 | filtri in uso | 1 solo antigrasso, 3 antigrasso e al carbone |
| 432 | timer di spegnimento | minuti che mancano |

I codici 6, 11, 45, 48, 53, 68, 70, 71, 72, 80, 101 e da 128 a 131, il significato del codice 5 e i valori 5, 20, 24 e 129 del codice 64 provengono dalle specifiche del produttore e non sono stati verificati. Tutti gli altri sono stati verificati su una Illusion.

## Usare la ricerca dei codici

1. In *Impostazioni → Dispositivi e servizi → Elica Connect Plus → Configura → Supporto e discovery → Ricerca dei codici* attiva **Ricerca dei codici: scrivili nel registro**. Non serve riavviare Home Assistant.
2. Apri *Impostazioni → Sistema → Registri*, scegli *Mostra i registri grezzi* dal menu ⋮ e cerca `DISCOVERY`.
3. Cambia **una sola** impostazione con l'app o il telecomando. Il registro mostra il codice che è cambiato, per esempio `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Un codice dal significato sconosciuto è contrassegnato con `[UNKNOWN]`.
4. Per averne conferma, riporta l'impostazione al valore di prima e controlla che cambi lo stesso codice.
5. Inserisci il codice nelle opzioni e disattiva la ricerca dei codici, perché il registro cresce in fretta.

## Senza il registro

Scarica la diagnostica dalla pagina del dispositivo, cambia una sola impostazione, scaricala di nuovo e confronta le sezioni `state_cache` dei due file. I dati personali sono nascosti. Se la ricerca dei codici è attiva, la sezione `last_messages` contiene anche gli ultimi 50 messaggi della cappa, con i nomi e i numeri ma senza testi né identificativi. Questi messaggi restano solo in memoria, non vengono salvati nello storico e si cancellano al riavvio.

## Da sapere

- La cappa comunica la qualità dell'aria (112) solo mentre la misura, di solito in modalità automatica. Fino a quel momento il sensore indica *Sconosciuto*.
- Non inviare mai codici sconosciuti per vedere che cosa fanno: agiscono su un apparecchio vero.

Hai trovato un codice o verificato un modello? Apri una segnalazione **Capability report**: sarà utile a tutti.
