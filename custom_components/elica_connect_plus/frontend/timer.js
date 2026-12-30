// Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
// Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
// Commercial use requires the written permission of the author.
// SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

// Timer dialog of the hood, opened from its timer entity on every page of Home Assistant. It asks
// nothing of the Elica cloud: it reads the entity and calls number.set_value. The seconds run on
// screen only, towards the end computed from the minutes that the hood reports. If the dialog
// cannot open, the usual one of Home Assistant does.
export const TEXT = {
  en: { title: "Timer", hours: "Hours", minutes: "Minutes", start: "Start", stop: "Stop timer", close: "Close", presets: "Quick durations", idle: "Choose when the motor should switch off, up to 4 hours from now.", active: "Time left, from the minutes reported by the hood", pending: "Waiting for confirmation…", offline: "Timer not available. Check the connection of the hood.", off: "Turn the motor on before starting the timer.", failed: "The hood did not confirm the timer. Check the hood before trying again.", refused: "The command failed or had no answer. Check the hood, then try again in a minute." },
  it: { title: "Timer", hours: "Ore", minutes: "Minuti", start: "Avvia", stop: "Ferma timer", close: "Chiudi", presets: "Durate rapide", idle: "Scegli tra quanto spegnere il motore, fino a 4 ore.", active: "Tempo residuo, dai minuti comunicati dalla cappa", pending: "In attesa di conferma…", offline: "Timer non disponibile. Controlla il collegamento della cappa.", off: "Accendi il motore prima di avviare il timer.", failed: "La cappa non ha confermato il timer. Controlla la cappa prima di riprovare.", refused: "Il comando non è riuscito o non ha avuto risposta. Controlla la cappa e riprova tra un minuto." },
  de: { title: "Timer", hours: "Stunden", minutes: "Minuten", start: "Starten", stop: "Timer stoppen", close: "Schließen", presets: "Schnellauswahl", idle: "Wähle, wann sich der Motor ausschalten soll, spätestens in 4 Stunden.", active: "Restzeit nach den von der Haube gemeldeten Minuten", pending: "Warten auf die Bestätigung…", offline: "Timer nicht verfügbar. Prüfe die Verbindung der Haube.", off: "Schalte den Motor ein, bevor du den Timer startest.", failed: "Die Haube hat den Timer nicht bestätigt. Sieh an der Haube nach, bevor du es erneut versuchst.", refused: "Der Befehl ist fehlgeschlagen oder blieb ohne Antwort. Sieh an der Haube nach und versuche es in einer Minute noch einmal." },
  es: { title: "Temporizador", hours: "Horas", minutes: "Minutos", start: "Iniciar", stop: "Detener temporizador", close: "Cerrar", presets: "Duraciones rápidas", idle: "Elige dentro de cuánto se apagará el motor, hasta 4 horas.", active: "Tiempo restante según los minutos que comunica la campana", pending: "Esperando confirmación…", offline: "Temporizador no disponible. Comprueba la conexión de la campana.", off: "Enciende el motor antes de iniciar el temporizador.", failed: "La campana no ha confirmado el temporizador. Compruébalo en la campana antes de volver a intentarlo.", refused: "La orden ha fallado o no ha tenido respuesta. Comprueba la campana e inténtalo de nuevo dentro de un minuto." },
  fr: { title: "Minuterie", hours: "Heures", minutes: "Minutes", start: "Démarrer", stop: "Arrêter la minuterie", close: "Fermer", presets: "Durées rapides", idle: "Choisissez dans combien de temps le moteur doit s'arrêter, jusqu'à 4 heures.", active: "Temps restant, d'après les minutes communiquées par la hotte", pending: "En attente de confirmation…", offline: "Minuterie indisponible. Vérifiez la connexion de la hotte.", off: "Allumez le moteur avant de démarrer la minuterie.", failed: "La hotte n'a pas confirmé la minuterie. Vérifiez la hotte avant de réessayer.", refused: "La commande a échoué ou est restée sans réponse. Vérifiez la hotte, puis réessayez dans une minute." },
  nl: { title: "Timer", hours: "Uren", minutes: "Minuten", start: "Starten", stop: "Timer stoppen", close: "Sluiten", presets: "Snelle keuzes", idle: "Kies over hoeveel tijd de motor moet uitschakelen, maximaal 4 uur.", active: "Resterende tijd volgens de minuten die de afzuigkap meldt", pending: "Wachten op bevestiging…", offline: "Timer niet beschikbaar. Controleer de verbinding van de afzuigkap.", off: "Zet de motor aan voordat je de timer start.", failed: "De afzuigkap heeft de timer niet bevestigd. Controleer de afzuigkap voordat je het opnieuw probeert.", refused: "De opdracht is mislukt of bleef zonder antwoord. Controleer de afzuigkap en probeer het over een minuut opnieuw." },
  pt: { title: "Temporizador", hours: "Horas", minutes: "Minutos", start: "Iniciar", stop: "Parar temporizador", close: "Fechar", presets: "Durações rápidas", idle: "Escolha daqui a quanto tempo o motor se desliga, até 4 horas.", active: "Tempo restante, segundo os minutos comunicados pelo exaustor", pending: "A aguardar confirmação…", offline: "Temporizador indisponível. Verifique a ligação do exaustor.", off: "Ligue o motor antes de iniciar o temporizador.", failed: "O exaustor não confirmou o temporizador. Verifique o exaustor antes de tentar novamente.", refused: "O comando falhou ou ficou sem resposta. Verifique o exaustor e tente novamente dentro de um minuto." },
};
export const PRESETS = [10, 20, 30, 60, 120];
export const LONGEST = 240;
const TAG = "elica-timer-dialog";
// Home Assistant reads the value in the unit that the user chose for the entity.
const UNIT_SECONDS = { d: 86400, h: 3600, min: 60, s: 1, ms: 0.001, "μs": 0.000001 };
const COLOURS = ["primary-color", "primary-text-color", "secondary-text-color", "text-primary-color",
  "card-background-color", "secondary-background-color", "divider-color", "primary-font-family"];

export function inUnit(minutes, unit = "min") {
  return minutes * 60 / UNIT_SECONDS[unit];
}

export function duration(hours, minutes) {
  const total = hours * 60 + minutes;
  return total >= 1 && total <= LONGEST ? total : null;
}

export function secondsLeft(attributes, now = Date.now()) {
  const end = Date.parse(attributes?.timer_ends_at ?? "");
  return Number.isFinite(end) ? Math.max(0, Math.ceil((end - now) / 1000)) : null;
}

export function clock(seconds) {
  return [Math.floor(seconds / 3600), Math.floor(seconds / 60) % 60, seconds % 60]
    .map((part) => String(part).padStart(2, "0")).join(":");
}

export function language(state, hass) {
  const chosen = state?.attributes?.integration_language;
  const wanted = chosen && chosen !== "auto" ? chosen : hass.locale?.language ?? hass.language ?? "en";
  // Brazilian Portuguese is another language for Home Assistant: like its other texts, in English.
  const short = wanted === "pt-BR" ? "en" : wanted.split("-")[0];
  return Object.hasOwn(TEXT, short) ? short : "en";
}

export function isTimer(detail, state) {
  // Only the first page of the usual dialog is replaced: history and settings stay reachable.
  return state?.attributes?.elica_timer === 1
    && (!detail.view || detail.view === "info") && (!detail.tab || detail.tab === "info");
}

const CSS = `
:host { font-family: var(--primary-font-family, Roboto, Arial, sans-serif); color: var(--primary-text-color, #202124); }
dialog { box-sizing: border-box; width: min(420px, calc(100vw - 32px)); max-height: calc(100dvh - 32px); overflow: auto; border: 1px solid var(--divider-color, #ddd); border-radius: 24px; padding: 26px; background: var(--card-background-color, #fff); color: inherit; box-shadow: 0 18px 80px #0004; }
dialog::backdrop { background: #0007; }
header { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
h2 { font-size: 24px; font-weight: 500; margin: 0; }
.hood { font-size: 13px; color: var(--secondary-text-color, #666); margin: 0 0 8px; }
button, select { font: inherit; box-sizing: border-box; }
button { cursor: pointer; min-height: 44px; border-radius: 14px; border: 1px solid var(--divider-color, #ddd); background: transparent; color: inherit; padding: 10px 14px; }
button:disabled { cursor: default; opacity: .45; }
button:focus-visible, select:focus-visible { outline: 3px solid var(--primary-color, #03a9f4); outline-offset: 3px; }
.close { font-size: 25px; line-height: 1; border: 0; width: 44px; padding: 0; }
.time { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 24px 0 18px; }
label { display: grid; gap: 8px; font-size: 14px; color: var(--secondary-text-color, #666); }
select { width: 100%; border: 1px solid var(--divider-color, #ddd); border-radius: 16px; background: var(--secondary-background-color, #f5f6f8); color: var(--primary-text-color, #202124); font-size: 32px; padding: 14px; min-height: 72px; }
select:disabled { opacity: .5; }
.main { width: 100%; background: var(--primary-color, #03a9f4); color: var(--text-primary-color, #fff); border: 0; font-weight: 600; min-height: 50px; }
.quick { font-size: 13px; color: var(--secondary-text-color, #666); margin: 24px 0 10px; }
.presets { display: flex; flex-wrap: wrap; gap: 8px; }
.presets button { flex: 1 1 28%; white-space: nowrap; padding: 10px; }
.presets button[aria-pressed=true] { border-color: var(--primary-color, #03a9f4); color: var(--primary-color, #03a9f4); }
.status { font-size: 14px; line-height: 1.5; color: var(--secondary-text-color, #666); min-height: 42px; margin: 18px 0 0; }
.left { display: block; font-size: 36px; font-variant-numeric: tabular-nums; margin: 18px 0 0; }
[hidden] { display: none !important; }
`;

function element(tag, properties = {}, ...children) {
  const node = Object.assign(document.createElement(tag), properties);
  node.append(...children);
  return node;
}

function choice(id, last) {
  const list = element("select", { id });
  for (let i = 0; i <= last; i++) list.append(new Option(String(i).padStart(2, "0"), String(i)));
  return list;
}

if (globalThis.customElements && !customElements.get(TAG)) {
  customElements.define(TAG, class extends HTMLElement {
    open(hass, entityId, state, page) {
      Object.assign(this, { hass, entityId, state, page, online: true, busy: false, error: null });
      this.text = TEXT[language(state, hass)];
      const { text } = this;
      this.hours = choice("hours", LONGEST / 60);
      this.minutes = choice("minutes", 59);
      this.minutes.value = "30";
      this.main = element("button", { type: "button", className: "main" });
      this.left = element("output", { className: "left", hidden: true });
      this.status = element("p", { className: "status", id: "status", role: "status" });
      this.status.setAttribute("aria-live", "polite");
      this.presets = PRESETS.map((value) => {
        const button = element("button", { type: "button", textContent: value < 60 ? `${value} min` : `${value / 60} h` });
        button.addEventListener("click", () => {
          this.hours.value = String(Math.floor(value / 60));
          this.minutes.value = String(value % 60);
          this.render();
        });
        return button;
      });
      const quick = element("div", { className: "presets", role: "group" }, ...this.presets);
      quick.setAttribute("aria-label", text.presets);
      const close = element("button", { type: "button", className: "close", textContent: "×" });
      close.setAttribute("aria-label", text.close);
      this.dialog = element("dialog", {},
        element("p", { className: "hood", textContent: state.attributes.friendly_name ?? "" }),
        element("header", {}, element("h2", { id: "title", textContent: text.title }), close),
        this.left,
        element("div", { className: "time" },
          element("label", {}, text.hours, this.hours), element("label", {}, text.minutes, this.minutes)),
        this.main,
        element("p", { className: "quick", textContent: text.presets }), quick, this.status);
      this.dialog.setAttribute("aria-labelledby", "title");
      this.dialog.setAttribute("aria-describedby", "status");
      this.attachShadow({ mode: "open" }).append(element("style", { textContent: CSS }), this.dialog);

      const style = getComputedStyle(page);
      for (const name of COLOURS) this.style.setProperty(`--${name}`, style.getPropertyValue(`--${name}`));
      this.style.colorScheme = hass.themes?.darkMode ? "dark" : "light";

      for (const list of [this.hours, this.minutes]) list.addEventListener("change", () => this.render());
      this.main.addEventListener("click", () => this.send());
      close.addEventListener("click", () => this.dialog.close());
      this.dialog.addEventListener("close", () => this.remove());
      this.dialog.addEventListener("click", (event) => {
        const box = this.dialog.getBoundingClientRect();
        const inside = event.clientX >= box.left && event.clientX <= box.right
          && event.clientY >= box.top && event.clientY <= box.bottom;
        if (event.target === this.dialog && !inside) this.dialog.close();
      });
      this.follow();
      this.render();
      this.dialog.showModal();
    }

    follow() {
      const { connection } = this.hass;
      this.lost = () => { this.online = false; this.render(); };
      this.back = () => {
        this.online = true;
        this.update(this.page.hass?.states?.[this.entityId]);
      };
      connection.addEventListener("disconnected", this.lost);
      connection.addEventListener("ready", this.back);
      Promise.resolve(connection.subscribeEvents((event) => {
        if (event.data.entity_id === this.entityId) this.update(event.data.new_state);
      }, "state_changed")).then(
        (stop) => { if (this.isConnected) this.unsubscribe = stop; else stop(); },
        () => { if (this.isConnected) this.lost(); });
      this.tick = setInterval(() => this.renderLeft(), 1000);
    }

    disconnectedCallback() {
      clearInterval(this.tick);
      this.unsubscribe?.();
      this.hass?.connection.removeEventListener?.("disconnected", this.lost);
      this.hass?.connection.removeEventListener?.("ready", this.back);
    }

    update(state) {
      this.state = state;
      this.error = null; // the state is newer
      this.render();
    }

    get chosen() {
      return duration(Number(this.hours.value), Number(this.minutes.value));
    }

    render() {
      const { text, state, busy } = this;
      const a = state?.attributes ?? {};
      const available = this.online && typeof a.timer_active === "boolean"
        && !["unavailable", "unknown"].includes(state.state);
      const active = a.timer_active === true;
      this.main.textContent = active ? text.stop : text.start;
      // A timer that waits for its confirmation can be stopped: the commands stay in order.
      this.main.disabled = !available || busy || (!active && (a.motor_on === false || this.chosen === null));
      for (const control of [this.hours, this.minutes, ...this.presets]) {
        control.disabled = !available || busy || active;
      }
      this.presets.forEach((button, i) => button.setAttribute("aria-pressed", String(PRESETS[i] === this.chosen)));
      this.running = available && active;
      this.renderLeft();
      this.status.textContent = !available ? text.offline
        : busy || a.timer_pending ? text.pending
          : this.error ?? (a.timer_confirmation === "not_confirmed" ? text.failed
            : active ? text.active : a.motor_on === false ? text.off : text.idle);
    }

    renderLeft() {
      const seconds = this.running ? secondsLeft(this.state.attributes) : null;
      this.left.hidden = seconds === null;
      if (seconds !== null) this.left.textContent = clock(seconds);
    }

    async send() {
      const { attributes } = this.state;
      const value = inUnit(attributes.timer_active ? 0 : this.chosen, attributes.unit_of_measurement);
      this.error = null;
      this.busy = true;
      this.render();
      try {
        if (!Number.isFinite(value)) throw new Error("unknown unit"); // never guess a duration
        await this.hass.callService("number", "set_value", { entity_id: this.entityId, value });
      } catch {
        this.error = this.text.refused;
      }
      this.busy = false;
      if (this.isConnected) this.render();
    }
  });

  document.addEventListener("hass-more-info", (event) => {
    const detail = event.detail ?? {};
    const page = document.querySelector("home-assistant")
      ?? event.composedPath().find((node) => node.hass);
    const hass = page?.hass;
    const state = hass?.states?.[detail.entityId];
    if (!isTimer(detail, state) || !hass.connection) return;
    document.querySelector(TAG)?.remove(); // a double click asks twice
    const dialog = document.createElement(TAG);
    document.body.append(dialog);
    try {
      dialog.open(hass, detail.entityId, state, page);
    } catch {
      dialog.remove(); // the usual dialog of Home Assistant opens
      return;
    }
    event.preventDefault();
    event.stopImmediatePropagation();
  }, true);
}
