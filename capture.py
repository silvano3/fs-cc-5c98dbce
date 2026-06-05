"""
Funnel Spy v2 — Captura automatizada de funil de quiz com SPA suporte.

Para cada etapa:
1. Capture screenshot + texto
2. Detecte tipo de input: text/radio/select/option-cards/só-continue
3. Preencha/marque uma resposta padrão
4. Clique no botão de avanço (Continue, Next, Submit)
5. Detecte mudança de DOM antes de prosseguir
"""
from playwright.sync_api import sync_playwright
import time
import os
import json
import hashlib
import re

URL_INICIAL = "https://cheatercatcher.ai/"
NOME_CONCORRENTE = "CheaterCatcher"
PASTA = "/root/funnel_spy/screenshots"
MAX_ETAPAS = 40

# Respostas padrão (caminho "tanto faz")
DEFAULT_NAME = "Alex"
DEFAULT_EMAIL = "spy.report.alex@gmail.com"
DEFAULT_AGE = "29"
DEFAULT_PHONE = "5551234567"

os.makedirs(PASTA, exist_ok=True)

etapas = []
visited_hashes = set()


def dom_signature(page):
    try:
        txt = page.evaluate("() => document.body.innerText || ''")
    except Exception:
        txt = ""
    norm = re.sub(r"\s+", " ", txt).strip().lower()
    return hashlib.md5(norm.encode("utf-8")).hexdigest(), txt


def try_accept_cookies(page):
    selectors = [
        "button:has-text('Accept all')",
        "button:has-text('Accept')",
        "button:has-text('Aceitar')",
        "button:has-text('Agree')",
        "button:has-text('I agree')",
        "button:has-text('Got it')",
        "button:has-text('Allow all')",
        "[id*='cookie'] button:has-text('Accept')",
    ]
    for sel in selectors:
        try:
            el = page.query_selector(sel)
            if el and el.is_visible():
                el.click(timeout=2000)
                time.sleep(0.6)
                print(f"   [cookie] aceitei via {sel}")
                return True
        except Exception:
            pass
    return False


def fill_text_inputs(page):
    """Preenche inputs de texto visíveis e vazios."""
    filled = 0
    try:
        inputs = page.query_selector_all("input:visible, textarea:visible")
    except Exception:
        inputs = []
    for inp in inputs:
        try:
            if not inp.is_visible() or not inp.is_enabled():
                continue
            itype = (inp.get_attribute("type") or "text").lower()
            if itype in ("hidden", "submit", "button", "checkbox", "radio", "file"):
                continue
            current = inp.input_value() if hasattr(inp, "input_value") else ""
            if current and current.strip():
                continue
            name_attr = (inp.get_attribute("name") or "").lower()
            ph = (inp.get_attribute("placeholder") or "").lower()
            aria = (inp.get_attribute("aria-label") or "").lower()
            field_hint = f"{name_attr} {ph} {aria} {itype}"

            if "email" in field_hint:
                val = DEFAULT_EMAIL
            elif "phone" in field_hint or "tel" in field_hint:
                val = DEFAULT_PHONE
            elif "age" in field_hint or itype == "number":
                val = DEFAULT_AGE
            elif "last" in field_hint and "name" in field_hint:
                val = "Smith"
            else:
                val = DEFAULT_NAME

            inp.fill(val, timeout=3000)
            filled += 1
            print(f"   [fill] '{val}' em ({itype}, {ph or aria or name_attr})")
        except Exception as e:
            pass
    return filled


def select_one_option(page):
    """
    Clica em UMA opção de quiz (radio/checkbox/option-card) se houver.
    Retorna True se selecionou algo.
    """
    # 1) Radio buttons
    try:
        radios = page.query_selector_all("input[type='radio']:visible")
        for r in radios:
            if r.is_visible() and r.is_enabled():
                try:
                    r.check(timeout=2000)
                except Exception:
                    r.click(timeout=2000)
                print(f"   [radio] marcou primeiro radio")
                return True
    except Exception:
        pass
    # 2) Checkboxes (marca o primeiro)
    try:
        cks = page.query_selector_all("input[type='checkbox']:visible")
        for c in cks:
            if c.is_visible() and c.is_enabled():
                try:
                    c.check(timeout=2000)
                except Exception:
                    c.click(timeout=2000)
                print(f"   [checkbox] marcou primeiro")
                return True
    except Exception:
        pass
    # 3) Option-cards: divs/buttons clicáveis com texto curto, em grupo
    card_selectors = [
        "[role='radio']:visible",
        "[role='option']:visible",
        "[data-option]:visible",
        "[class*='option']:visible",
        "[class*='choice']:visible",
        "[class*='answer']:visible",
        "[class*='card'][role='button']:visible",
        "label:visible",  # labels clicáveis associados a inputs
    ]
    for sel in card_selectors:
        try:
            els = page.query_selector_all(sel)
            visible = []
            for e in els:
                try:
                    if not e.is_visible():
                        continue
                    box = e.bounding_box()
                    if not box or box["width"] < 40 or box["height"] < 30:
                        continue
                    txt = (e.inner_text() or "").strip()
                    low = txt.lower()
                    if any(x in low for x in ["continue", "next", "submit", "login", "sign in", "privacy", "terms", "back"]):
                        continue
                    visible.append((e, txt))
                except Exception:
                    continue
            if len(visible) >= 2:
                # parece grupo de opções → clica na primeira
                e, txt = visible[0]
                try:
                    e.scroll_into_view_if_needed(timeout=2000)
                    e.click(timeout=3000)
                    print(f"   [option-card via {sel}] clique em '{txt[:40]}'")
                    return True
                except Exception:
                    try:
                        e.click(force=True, timeout=3000)
                        print(f"   [option-card force via {sel}] '{txt[:40]}'")
                        return True
                    except Exception:
                        continue
        except Exception:
            continue
    return False


def click_advance(page):
    """Clica em Continue/Next/Submit. Retorna (ok, label)."""
    advance_selectors = [
        "button:has-text('Continue'):visible",
        "button:has-text('Next'):visible",
        "button:has-text('Submit'):visible",
        "button:has-text('Get my report'):visible",
        "button:has-text('Get Started'):visible",
        "button:has-text('Start'):visible",
        "button:has-text('Begin'):visible",
        "button:has-text('Search'):visible",
        "button[type='submit']:visible",
        "input[type='submit']:visible",
        "a:has-text('Continue'):visible",
        "a:has-text('Next'):visible",
        "[role='button']:has-text('Continue'):visible",
        "[role='button']:has-text('Next'):visible",
    ]
    for sel in advance_selectors:
        try:
            els = page.query_selector_all(sel)
            for el in els:
                try:
                    if not el.is_visible() or not el.is_enabled():
                        continue
                    box = el.bounding_box()
                    if not box or box["width"] < 30 or box["height"] < 20:
                        continue
                    txt = (el.inner_text() or "").strip()
                    el.scroll_into_view_if_needed(timeout=2000)
                    el.click(timeout=4000)
                    print(f"   [advance via {sel}] '{txt[:40]}'")
                    return True, txt
                except Exception:
                    continue
        except Exception:
            continue
    # fallback: qualquer botão grande visível com texto razoável
    try:
        els = page.query_selector_all("button:visible, [role='button']:visible, a.btn:visible")
        for el in els:
            try:
                if not el.is_visible() or not el.is_enabled():
                    continue
                box = el.bounding_box()
                if not box or box["width"] < 60 or box["height"] < 30:
                    continue
                txt = (el.inner_text() or "").strip()
                low = txt.lower()
                if any(x in low for x in ["login", "sign in", "menu", "privacy", "terms", "cookie", "back", "decline"]):
                    continue
                if not txt:
                    continue
                el.scroll_into_view_if_needed(timeout=2000)
                el.click(timeout=4000)
                print(f"   [advance fallback] '{txt[:40]}'")
                return True, txt
            except Exception:
                continue
    except Exception:
        pass
    return False, None


def capture_step(page, etapa_num):
    nome_arquivo = f"{PASTA}/{etapa_num:02d}_etapa.png"
    try:
        page.screenshot(path=nome_arquivo, full_page=True)
    except Exception as e:
        print(f"   [!] full_page falhou: {e}; viewport-only")
        try:
            page.screenshot(path=nome_arquivo, full_page=False)
        except Exception as e2:
            print(f"   [!] screenshot total falhou: {e2}")
    try:
        titulo = page.title()
    except Exception:
        titulo = ""
    try:
        url_atual = page.url
    except Exception:
        url_atual = ""

    sig, texto = dom_signature(page)
    etapas.append({
        "numero": etapa_num,
        "arquivo": os.path.relpath(nome_arquivo, "/root/funnel_spy"),
        "titulo": titulo,
        "url": url_atual,
        "texto": texto[:4000],
        "sig": sig,
    })
    visited_hashes.add(sig)
    print(f"[OK] Etapa {etapa_num:02d} | {url_atual[:70]} | sig={sig[:8]} | {len(texto)} chars")
    return sig


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--no-sandbox", "--disable-blink-features=AutomationControlled"],
        )
        context = browser.new_context(
            viewport={"width": 1280, "height": 900},
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
            locale="en-US",
        )
        page = context.new_page()
        print(f"[*] Indo para {URL_INICIAL}")
        page.goto(URL_INICIAL, wait_until="domcontentloaded", timeout=60000)
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        time.sleep(2)
        try_accept_cookies(page)
        time.sleep(1)

        etapa = 0
        capture_step(page, etapa)
        last_sig = etapas[-1]["sig"]

        consecutive_no_change = 0

        while etapa < MAX_ETAPAS:
            # Tenta preencher inputs e selecionar opção
            filled = fill_text_inputs(page)
            time.sleep(0.4)
            selected = select_one_option(page)
            time.sleep(0.4)

            ok, label = click_advance(page)
            if not ok:
                # Pode ser tela de loading animada. Espera mais e tenta de novo.
                print("[!] Nenhum botão de avanço. Aguardando loading (até 120s)...")
                start_wait = time.time()
                found_during_wait = False
                while time.time() - start_wait < 120:
                    time.sleep(5)
                    # captura intermediária se DOM mudou
                    new_sig_wait, _ = dom_signature(page)
                    if new_sig_wait != last_sig and new_sig_wait not in visited_hashes:
                        etapa += 1
                        last_sig = capture_step(page, etapa)
                    ok2, label2 = click_advance(page)
                    if ok2:
                        print(f"   [✓] botão apareceu após {int(time.time()-start_wait)}s: '{label2}'")
                        ok, label = ok2, label2
                        found_during_wait = True
                        break
                if not found_during_wait:
                    print("[!] Sem botão após 120s. Encerrando.")
                    break

            # Espera DOM atualizar
            try:
                page.wait_for_load_state("networkidle", timeout=12000)
            except Exception:
                pass
            time.sleep(2)
            try_accept_cookies(page)

            new_sig, _ = dom_signature(page)
            if new_sig == last_sig:
                consecutive_no_change += 1
                print(f"   [=] DOM não mudou (tentativa {consecutive_no_change})")
                if consecutive_no_change >= 3:
                    print("[!] DOM estático após 3 tentativas. Encerrando.")
                    break
                # tenta scroll + nova rodada
                try:
                    page.mouse.wheel(0, 600)
                except Exception:
                    pass
                time.sleep(1)
                continue
            consecutive_no_change = 0

            if new_sig in visited_hashes:
                print(f"[!] DOM já visitado ({new_sig[:8]}). Loop possível. Encerrando.")
                break

            etapa += 1
            last_sig = capture_step(page, etapa)

        with open("/root/funnel_spy/etapas.json", "w", encoding="utf-8") as f:
            json.dump({
                "concorrente": NOME_CONCORRENTE,
                "url_inicial": URL_INICIAL,
                "total_etapas": len(etapas),
                "etapas": etapas,
            }, f, ensure_ascii=False, indent=2)

        browser.close()
        print(f"\n[FIM] {len(etapas)} etapas capturadas em /root/funnel_spy/")


if __name__ == "__main__":
    main()
