# Trovare i codici di una cappa

🇬🇧 [English](DISCOVERY.md) · 🇩🇪 [Deutsch](DISCOVERY.de.md) · 🇪🇸 [Español](DISCOVERY.es.md) · 🇫🇷 [Français](DISCOVERY.fr.md)

Ogni funzione di una cappa Elica è un numero, il codice, con un valore. L'integrazione conosce i modelli da 2 a 10. Per un'altra cappa, o per attivare una funzione a mano, trova il suo codice una volta sola e scrivilo nelle opzioni.

## Codici noti

| Codice | Significato | Valori |
|---|---|---|
| 5 | avvisi di guasto | 0–255 |
| 11 | tipo di piano cottura | 0–3 |
| 64 | modalità ventola | 1 manuale, 4 e 8 boost, 16, 20 e 24 auto, 129 spegnimento ritardato |
| 69 | timer della velocità | minuti: 15 a velocità 4, 5 a velocità 5 |
| 72 | comandi remoti abilitati | 0/1 |
| 96 | luce principale | 0–100 |
| 97 | colore della luce principale | 0 calda, 100 fredda |
| 100 | luce ambiente | 0–100 |
| 110 | velocità ventola | 0–5 |
| 112 | qualità dell'aria | da 1 ottima a 5 pessima |
| 128, 129 | livello filtro grassi e carbone | 0–100 |
| 131 | filtri in uso | 1 grassi, 3 anche carbone |
| 432 | timer di spegnimento | minuti rimasti |

I codici 11, 72, 128, 129 e 131 e il significato del 5 vengono dalla descrizione del produttore; anche i valori 20, 24 e 129 del codice 64. Gli altri sono stati verificati su una Illusion.

## Cercare con la modalità discovery

1. In *Impostazioni → Dispositivi e servizi → Elica Connect Plus → Configura* accendi **Discovery**. Non serve riavviare.
2. Apri *Impostazioni → Sistema → Log* mostra il log completo (menu ⋮) e cerca `DISCOVERY`.
3. Cambia **una** cosa sola con l'app o il telecomando. Il log mostra il codice che si è mosso, per esempio `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Un codice senza significato noto ha il segno `[UNKNOWN]`.
4. Ripeti il cambiamento al contrario, per esserne sicuro.
5. Scrivi il codice nelle opzioni e spegni discovery: il log cresce in fretta.

## Senza il log

Scarica la diagnostica dalla pagina del dispositivo, cambia una cosa, scaricala di nuovo e confronta le sezioni `state_cache`. I dati personali sono nascosti. Con discovery acceso, `last_messages` contiene anche gli ultimi 50 messaggi della cappa: si vedono nomi e numeri, non testi e identificativi. Restano in memoria, mai nello storico, e spariscono al riavvio.

## Da sapere

- La qualità dell'aria (112) arriva solo mentre la cappa la misura, di solito in automatico: fino ad allora il sensore non è disponibile.
- Non inviare mai codici ignoti per provarli: agiscono su un apparecchio vero.

Hai trovato un codice o verificato un modello? Apri una segnalazione **Capability report**: aiuta tutti.
