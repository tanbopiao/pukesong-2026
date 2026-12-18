import os
import time, json
from playwright.sync_api import sync_playwright

CFT = os.environ.get("CHROME_PATH", "chromium")
URL = "https://www.huodouai.com/ras/showroom.html"
OUT_DIR = "/tmp/pkvid"
LOG = {"t0": None}

def mark(k):
    LOG[k] = round(time.time(), 2)

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=CFT, headless=True,
        args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"],
    )
    ctx = browser.new_context(
        viewport={"width": 1280, "height": 720},
        ignore_https_errors=True,
        record_video_dir=OUT_DIR,
        record_video_size={"width": 1280, "height": 720},
    )
    page = ctx.new_page()
    mark("t_page_created")
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(6000)

    # ---- warm-up: sample video + AI model load (trimmed later) ----
    try:
        page.click("#rcDemoBtn", timeout=5000)
    except Exception as e:
        print("rcDemoBtn fail", e)
    page.wait_for_timeout(1500)
    try:
        page.click("#rcAiBtn", timeout=5000)
    except Exception as e:
        print("rcAiBtn fail", e)
    status = ""
    for i in range(40):
        try:
            status = page.inner_text("#rcAiStatus")
        except Exception:
            pass
        if "识别中" in status:
            break
        page.wait_for_timeout(5000)
    print("ai status after warmup:", status)
    page.wait_for_timeout(10000)  # let detections accumulate
    mark("t_warmup_done")

    # ===== performance =====
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(3000)
    mark("t_perf_start")

    # tour step 1
    try:
        page.click("#tourBtn", timeout=5000)
        page.wait_for_timeout(6000)
        page.click("#tourSkip", timeout=5000)
    except Exception as e:
        print("tour fail", e)
    page.wait_for_timeout(1500)

    # typed phrase -> ticket
    try:
        el = page.query_selector("#sayInput")
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(1200)
        page.fill("#sayInput", "")
        page.type("#sayInput", "3号桌客人反映菜里有异物，请尽快处理", delay=90)
        page.wait_for_timeout(1000)
        page.click("#saySend")
        page.wait_for_timeout(2500)
    except Exception as e:
        print("type fail", e)
    try:
        b = page.query_selector("#board")
        b.scroll_into_view_if_needed()
    except Exception:
        pass
    page.wait_for_timeout(5000)
    mark("t_ticket_done")

    # preset chip (second intent)
    try:
        chips = page.query_selector_all("#presetChips button")
        print("chips:", len(chips))
        if chips:
            chips[0].scroll_into_view_if_needed()
            page.wait_for_timeout(800)
            chips[0].click()
            page.wait_for_timeout(2000)
            b = page.query_selector("#board")
            b.scroll_into_view_if_needed()
            page.wait_for_timeout(4000)
    except Exception as e:
        print("chip fail", e)
    mark("t_chip_done")

    # AI recognition view
    try:
        c = page.query_selector("#camView")
        c.scroll_into_view_if_needed()
        page.wait_for_timeout(9000)
        d = page.query_selector("#rcDets")
        d.scroll_into_view_if_needed()
        page.wait_for_timeout(4000)
    except Exception as e:
        print("cam fail", e)
    mark("t_ai_done")

    # feed
    try:
        f = page.query_selector("#feed")
        f.scroll_into_view_if_needed()
        page.wait_for_timeout(4000)
    except Exception as e:
        print("feed fail", e)

    # offline finale
    ctx.set_offline(True)
    page.wait_for_timeout(1500)
    try:
        d = page.query_selector("#rcDets")
        d.scroll_into_view_if_needed()
        page.wait_for_timeout(5000)
        b = page.query_selector("#board")
        b.scroll_into_view_if_needed()
        page.wait_for_timeout(5000)
    except Exception as e:
        print("offline fail", e)
    mark("t_offline_done")
    page.wait_for_timeout(3000)

    video = page.video
    ctx.close()
    path = video.path()
    browser.close()

LOG["video_path"] = str(path)
with open(os.environ.get("WORKSPACE", ".") + "/.tmp/pkvid/timing.json", "w") as f:
    json.dump(LOG, f, ensure_ascii=False, indent=2)
print(json.dumps(LOG, ensure_ascii=False, indent=2))
