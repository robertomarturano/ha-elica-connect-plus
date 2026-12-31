// Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
// Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
// Commercial use requires the written permission of the author.
// SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

// Completes the settings dialog of this integration: an icon for each entry of the menu, a button
// back to the menu, colour flags in the list of the languages, which Windows does not have, and a
// last page of the report that only closes, without "Options saved": nothing is saved there.
// Home Assistant offers none of them. If its dialog changes they go missing and nothing else does.
export const ICONS = {
  functions: "mdi:fan", codes: "mdi:numeric", connection: "mdi:cloud-sync",
  language: "mdi:translate", release_check: "mdi:update", support: "mdi:lifebuoy",
  report: "mdi:bug-outline", discovery: "mdi:magnify",
};
export const BACK = {
  en: "Main menu", it: "Menu principale", de: "Hauptmenü", es: "Menú principal",
  fr: "Menu principal", nl: "Hoofdmenu", pt: "Menu principal",
};
const DOMAIN = "elica_connect_plus";
const DIALOG = "dialog-data-entry-flow";
const FONT = "Elica Country Flags";
const OPENING = 30000; // ms to wait for the dialog

function icon(name, slot) {
  const element = document.createElement("ha-icon");
  element.slot = slot;
  element.setAttribute("icon", name);
  element.dataset.elica = "";
  return element;
}

function addIcon(row) {
  const name = Object.hasOwn(ICONS, row.step) && ICONS[row.step];
  if (!name || row.getRootNode().host?.localName !== "step-flow-menu") return;
  if (row.querySelector("[data-elica]")) return;
  const old = row.localName === "ha-list-item"; // Home Assistant 2026.7
  if (old) row.setAttribute("graphic", "icon");
  row.prepend(icon(name, old ? "graphic" : "start"));
}

function pageLanguage({ step, hass }) {
  const chosen = step.step_id?.match(/_lang_([a-z]{2})$/)?.[1];
  const language = chosen ?? (hass?.locale?.language ?? hass?.language ?? "en").split("-")[0];
  return language in BACK ? language : "en";
}

function addBack(footer, flow, isClosed) {
  const form = footer.getRootNode().querySelector?.("step-flow-form");
  if (!form?.step || footer.querySelector("[data-elica]")) return;
  const { step, hass } = form;
  const button = document.createElement("ha-button");
  button.slot = "secondaryAction";
  button.setAttribute("appearance", "plain");
  button.dataset.elica = "";
  button.append(icon("mdi:arrow-left", "start"), BACK[pageLanguage(form)]);
  button.addEventListener("click", async () => {
    const save = footer.querySelector('[slot="primaryAction"]');
    if (button.disabled || save?.loading) return; // already going back, or saving
    button.disabled = true;
    form.inert = true;
    if (save) save.disabled = true;
    const close = (id) => flow.deleteFlow(hass, id).catch(() => {}); // may be gone already
    // A new dialog session opens at the menu; the page left is closed without saving it.
    const stepPromise = flow.createFlow(hass, step.handler);
    form.dispatchEvent(
      new CustomEvent("flow-update", { bubbles: true, composed: true, detail: { stepPromise } }),
    );
    try {
      const menu = await stepPromise;
      close(step.flow_id);
      if (isClosed()) close(menu.flow_id);
    } catch {
      // Home Assistant shows the error.
    }
  });
  footer.prepend(button);
}

const isLastPage = (form) => /^report_ready(_lang_[a-z]{2})?$/.test(form?.step?.step_id ?? "");

/** The last button of the report closes the window, as its name says, and sends nothing. */
function finish(event, dialog) {
  const button = event.composedPath().find((node) => node.slot === "primaryAction");
  if (!isLastPage(button?.getRootNode().querySelector?.("step-flow-form"))) return;
  if (typeof dialog.closeDialog !== "function") return; // Home Assistant goes on by itself
  event.stopImmediatePropagation();
  dialog.closeDialog();
}

/** There Enter only opens the link it is pressed on: Home Assistant would send the page too. */
function openLinkOnly(event) {
  if (event.key !== "Enter") return;
  const form = event.composedPath().find((node) => node.localName === "step-flow-form");
  if (isLastPage(form)) event.stopImmediatePropagation();
}

const isLanguageList = (element) =>
  element.localName === "ha-selector-select" &&
  /^integration_language(_lang_[a-z]{2})?$/.test(element.selector?.select?.translation_key ?? "");

/** Call visit for each element under a node, in the shadow roots too, now and when it changes. */
function follow(start, visit) {
  const observers = [];
  const seen = new WeakSet();
  const undefinedYet = new WeakSet();
  let active = true;
  const walk = (node) => {
    if (!active || node.nodeType !== Node.ELEMENT_NODE) return;
    visit(node);
    if (node.shadowRoot && !seen.has(node.shadowRoot)) {
      seen.add(node.shadowRoot);
      const observer = new MutationObserver((changes) => {
        for (const change of changes) change.addedNodes.forEach(walk);
      });
      observer.observe(node.shadowRoot, { childList: true, subtree: true });
      observers.push(observer);
      [...node.shadowRoot.children].forEach(walk);
    }
    [...node.children].forEach(walk);
    // Home Assistant loads some elements only when they are needed.
    const name = node.localName;
    if (name.includes("-") && !customElements.get(name) && !undefinedYet.has(node)) {
      undefinedYet.add(node);
      customElements.whenDefined(name).then(() => walk(node), () => {});
    }
    // The elements of Home Assistant draw their content a moment later.
    if (node.updateComplete && !seen.has(node)) {
      seen.add(node);
      Promise.resolve(node.updateComplete).then(() => walk(node), () => {});
    }
  };
  walk(start);
  return () => {
    active = false;
    observers.forEach((observer) => observer.disconnect());
  };
}

function addFlags(list) {
  const family = getComputedStyle(list).fontFamily || "sans-serif";
  return follow(list, ({ shadowRoot }) => {
    if (!shadowRoot || shadowRoot.querySelector("style[data-elica]")) return;
    const style = document.createElement("style");
    style.dataset.elica = "";
    style.textContent = `:host, * { font-family: "${FONT}", ${family} !important; }`;
    shadowRoot.append(style);
  });
}

export function install(fontAddress) {
  const font = new FontFace(FONT, `url("${fontAddress}")`, { unicodeRange: "U+1F1E6-1F1FF" });
  document.fonts.add(font);
  const open = new Set();

  function complete(dialog, flow) {
    const stops = [];
    const lists = new WeakSet();
    let closed = false;
    const stop = () => {
      closed = true;
      stops.forEach((end) => end());
      open.delete(stop);
    };
    const onClosed = (event) => event.target === dialog && stop();
    dialog.addEventListener("dialog-closed", onClosed);
    stops.push(() => dialog.removeEventListener("dialog-closed", onClosed));
    const onClick = (event) => finish(event, dialog);
    for (const [name, listener] of [["click", onClick], ["keydown", openLinkOnly]]) {
      dialog.addEventListener(name, listener, true);
      stops.push(() => dialog.removeEventListener(name, listener, true));
    }
    open.add(stop);
    stops.push(
      follow(dialog, (element) => {
        if (element.step) addIcon(element);
        if (element.localName === "ha-dialog-footer") addBack(element, flow, () => closed);
        if (isLanguageList(element) && !lists.has(element)) {
          lists.add(element);
          font.load().then(() => closed || stops.push(addFlags(element)), () => {});
        }
      }),
    );
  }

  function opening({ detail }) {
    const { domain, flowConfig } = detail?.dialogParams ?? {};
    if (detail?.dialogTag !== DIALOG || domain !== DOMAIN) return;
    if (flowConfig?.flowType !== "options_flow") return;
    const root = document.querySelector("home-assistant")?.shadowRoot;
    if (!root) return;
    let timer;
    const observer = new MutationObserver(() => find());
    const stop = () => {
      clearTimeout(timer);
      observer.disconnect();
      open.delete(stop);
    };
    const find = () => {
      const dialog = root.querySelector(DIALOG);
      if (!dialog) return;
      stop();
      complete(dialog, flowConfig);
    };
    open.add(stop);
    timer = setTimeout(stop, OPENING);
    observer.observe(root, { childList: true });
    find();
  }

  document.addEventListener("show-dialog", opening, true);
  return () => {
    document.removeEventListener("show-dialog", opening, true);
    [...open].forEach((stop) => stop());
    document.fonts.delete(font);
  };
}

if (/^https?:/.test(import.meta.url)) install(new URL("country-flags.woff2", import.meta.url).href);
