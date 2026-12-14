#!/usr/bin/env python3
"""
Auto Trend Pipeline: Google Trends (India AI/Tech) -> YouTube trending topics
-> Script (Ollama local / ChatGPT prompt saved) -> TTS voiceover ->
Vertical 1080x1920 video (Pillow cards + ffmpeg) -> caption with SoundWave link.
No paid APIs. Run with Python312 (edge_tts/pillow/yt_dlp installed there).
"""
import argparse, json, os, re, subprocess, sys, textwrap, datetime
import requests

SOUNDWAVE = "https://soundwave.in/download"
OUTDIR = r"C:\Users\pc\Agency\05_Videos"
WORK = os.path.join(OUTDIR, "pipeline_work")

def sh(cmd, timeout=300):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
    return r.stdout, r.stderr, r.returncode

AI_TECH_RE = re.compile(
    r"\b(ai|a\.i\.|artificial intelligence|chatgpt|gpt|openai|gemini|copilot|"
    r"grok|llm|machine learning|deep learning|robot|robotics|automation|"
    r"tech|technology|software|app|startup|saas|cyber|coding|programmer|"
    r"samsung|apple|iphone|android|pixel|oneplus|xiaomi|vivo|oppo|realme|"
    r"google|microsoft|meta|whatsapp|instagram|youtube|telegram|snapchat|"
    r"laptop|computer|chip|semiconductor|nvidia|intel|amd|qualcomm|"
    r"sarvam|ollama|open source|internet|5g|6g|iot|drone|ev|tesla)\b", re.I)

def filter_ai_tech(items):
    """Keep only AI/tech-related trends (channel is AI/Tech India).
    Return matched items, or [] if none match."""
    return [t for t in items if AI_TECH_RE.search(t)]

def get_trends(geo="IN", limit=8):
    # 1) Google Trends RSS (verified live 2026-12: old daily/rss endpoint 404s,
    #    new endpoint is trends.google.com/trending/rss).
    #    Filter to AI/tech only — channel content stays on-brand; if the daily
    #    top-20 has no AI/tech item (common), fall through to curated list.
    try:
        url = f"https://trends.google.com/trending/rss?geo={geo}"
        t = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=20).text
        items = re.findall(r"<title>([^<]+)</title>", t)[1:21]
        matched = filter_ai_tech(items)[:limit]
        if matched:
            return matched, "rss+ai-filter"
        print(f"[trends] rss live but no AI/tech match in: {items[:5]}...")
    except Exception as e:
        print(f"[trends] rss failed: {type(e).__name__}")
    # 2) pytrends fallback (trending_searches endpoint deprecated 404 as of 2026-12)
    try:
        from pytrends.request import TrendReq
        p = TrendReq(hl="en-IN", tz=330)
        df = p.trending_searches(geo)
        items = df.iloc[:, 0].astype(str).tolist()[:limit]
        if items:
            return items, "pytrends"
    except Exception as e:
        print(f"[trends] pytrends unavailable: {type(e).__name__}")
    # 3) curated fallback (AI/Tech India, refreshed from web search evidence)
    return ["artificial intelligence india", "chatgpt india", "sarvam ai",
            "generative ai india", "ai startups india", "machine learning jobs india",
            "india ai summit", "openai india"][:limit], "curated-fallback"

def get_youtube_topics(query="artificial intelligence trending India", n=5):
    cmd = f'yt-dlp -j --flat-playlist --no-warnings "ytsearch{n}:{query}"'
    out, err, rc = sh(cmd, timeout=180)
    vids = []
    if rc == 0 and out.strip():
        for line in out.strip().splitlines():
            try:
                d = json.loads(line)
                vids.append({"title": d.get("title"), "url": d.get("url") or d.get("webpage_url"),
                            "views": d.get("view_count")})
            except Exception:
                pass
    return vids

def ollama_generate(prompt, model="qwen2.5:1.5b", timeout=180):
    r = requests.post("http://127.0.0.1:11434/api/generate",
                      json={"model": model, "prompt": prompt, "stream": False},
                      timeout=timeout)
    r.raise_for_status()
    return r.json().get("response", "").strip()

def build_script(trend, yt_topics):
    titles = "; ".join(v["title"] for v in yt_topics if v.get("title")) or trend
    prompt = (
        f"You are a viral short-video scriptwriter. Topic (trending in India): {trend}. "
        f"Reference YouTube trending videos: {titles}. "
        "Write a 45-60 second vertical Shorts/Reels script in Hinglish (Hindi-English mix), "
        "with a strong 3-second hook. Output ONLY JSON, no markdown: "
        '{"title": "...", "hook": "...", "scenes": ["...", "...", "..."], '
        '"cta": "Download SoundWave app ..."}. Keep each scene under 22 words.'
    )
    with open(os.path.join(WORK, "chatgpt_prompt.txt"), "w", encoding="utf-8") as f:
        f.write(prompt)
    try:
        raw = ollama_generate(prompt)
        m = re.search(r"\{.*\}", raw, re.S)
        data = json.loads(m.group(0)) if m else None
        if data and data.get("scenes"):
            return data, "ollama-qwen2.5:1.5b"
    except Exception as e:
        print(f"[script] ollama failed, using template: {type(e).__name__}")
    return {
        "title": f"{trend.title()} — India AI Trend Update",
        "hook": "Ruko! AI ne India mein dhamaka kar diya hai!",
        "scenes": [
            f"Aaj Google Trends India pe sabse zyada search ho raha hai: {trend}.",
            "YouTube pe is topic ki videos millions mein views la rahi hain.",
            "Experts bol rahe hain — ye sirf shuruaat hai, AI har industry badal dega.",
            "Students aur professionals ke liye ye golden time hai skill seekhne ka.",
        ],
        "cta": f"AI ki duniya se judne ke liye SoundWave app download karo: {SOUNDWAVE}",
    }, "template"

def tts(text, out_mp3):
    """Generate MP3 voiceover. 1) edge-tts cloud (may be 403-blocked).
    2) Offline fallback: Windows SAPI TTS via PowerShell System.Speech -> WAV
    -> ffmpeg MP3 (no internet required, verified working on this machine)."""
    try:
        import asyncio, edge_tts
        async def _go():
            await edge_tts.Communicate(text, "en-IN-NeerjaNeural").save(out_mp3)
        asyncio.run(_go())
        if os.path.isfile(out_mp3) and os.path.getsize(out_mp3) > 5000:
            return
        raise RuntimeError("edge-tts wrote empty file")
    except Exception as e:
        print(f"[tts] edge-tts unavailable ({type(e).__name__}), using offline SAPI fallback")
    # Offline fallback: PowerShell System.Speech (verified: real WAV output,
    # unlike pyttsx3 save_to_file which writes a header-only 46-byte file).
    work_txt = out_mp3 + ".txt"
    work_wav = out_mp3 + ".wav"
    with open(work_txt, "w", encoding="utf-8-sig") as f:
        f.write(text)
    ps = (
        "Add-Type -AssemblyName System.Speech;"
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer;"
        "$z = $s.GetInstalledVoices() | Where-Object { $_.VoiceInfo.Name -like '*Zira*' } | Select-Object -First 1;"
        "if ($z) { $s.SelectVoice($z.VoiceInfo.Name) };"
        "$s.Rate = 1;"
        "$s.SetOutputToWaveFile('" + work_wav + "');"
        "$s.Speak([System.IO.File]::ReadAllText('" + work_txt + "', [System.Text.Encoding]::UTF8));"
        "$s.Dispose()"
    )
    r = subprocess.run(["powershell.exe", "-NoProfile", "-Command", ps],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        raise RuntimeError(f"SAPI TTS failed: {(r.stderr or r.stdout)[-400:]}")
    if not os.path.isfile(work_wav) or os.path.getsize(work_wav) < 10000:
        raise RuntimeError("SAPI TTS produced no/empty audio")
    o, e, rc = sh(f'ffmpeg -y -v error -i "{work_wav}" -codec:a libmp3lame -b:a 160k "{out_mp3}"')
    if rc != 0:
        raise RuntimeError(f"wav->mp3 failed: {e[-400:]}")
    if not os.path.isfile(out_mp3) or os.path.getsize(out_mp3) < 5000:
        raise RuntimeError("mp3 conversion produced no audio")
    for tmp in (work_wav, work_txt):
        try: os.remove(tmp)
        except OSError: pass

def render_video(script, voice_mp3, final_mp4, stamp):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1080, 1920
    # scene durations from script weights
    lines = [script["hook"]] + script["scenes"] + [script["cta"]]
    weights = [len(x.split()) for x in lines]
    total_w = sum(weights) or 1
    # ffprobe audio length
    out, _, _ = sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{voice_mp3}"')
    try:
        total_dur = float(out.strip())
    except Exception:
        total_dur = 45.0
    durs = [max(2.5, total_dur * w / total_w) for w in weights]
    fonts = [r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\arial.ttf"]
    def font(sz):
        for f in fonts:
            try: return ImageFont.truetype(f, sz)
            except Exception: pass
        return ImageFont.load_default()
    cards = []
    for i, (ln, d) in enumerate(zip(lines, durs)):
        img = Image.new("RGB", (W, H), (18, 18, 46) if i % 2 == 0 else (10, 10, 30))
        dr = ImageDraw.Draw(img)
        # title bar
        dr.rectangle([0, 0, W, 170], fill=(124, 58, 237))
        t = "\n".join(textwrap.wrap(script["title"], 34))
        dr.multiline_text((50, 35), t, font=font(52), fill="white", spacing=8)
        wrapped = "\n".join(textwrap.wrap(ln, 26))
        dr.multiline_text((60, 500), wrapped, font=font(64), fill="white", spacing=16)
        dr.text((50, H-130), "SoundWave  |  soundwave.in/download", font=font(40), fill=(180, 180, 255))
        p = os.path.join(WORK, f"card_{stamp}_{i}.png")
        img.save(p)
        cards.append((p, d))
    # per-card video segments then concat
    segs = []
    for i, (p, d) in enumerate(cards):
        seg = os.path.join(WORK, f"seg_{stamp}_{i}.mp4")
        cmd = (f'ffmpeg -y -loop 1 -i "{p}" -c:v libx264 -tune stillimage -pix_fmt yuv420p '
               f'-r 30 -t {d:.2f} "{seg}"')
        o, e, rc = sh(cmd, timeout=180)
        if rc != 0:
            raise RuntimeError(f"ffmpeg card {i} failed: {e[-400:]}")
        segs.append(seg)
    listf = os.path.join(WORK, f"list_{stamp}.txt")
    with open(listf, "w") as f:
        for s in segs:
            f.write(f"file '{s}'\n")
    tmp = os.path.join(WORK, f"silent_{stamp}.mp4")
    o, e, rc = sh(f'ffmpeg -y -f concat -safe 0 -i "{listf}" -c:v libx264 -pix_fmt yuv420p "{tmp}"', timeout=300)
    if rc != 0:
        raise RuntimeError(f"concat failed: {e[-400:]}")
    o, e, rc = sh(f'ffmpeg -y -i "{tmp}" -i "{voice_mp3}" -c:v copy -c:a aac -b:a 160k '
                  f'-af loudnorm=I=-16:TP=-1.5:LRA=11 -shortest "{final_mp4}"', timeout=300)
    if rc != 0:
        raise RuntimeError(f"mux failed: {e[-400:]}")
    return final_mp4, round(total_dur, 1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--geo", default="IN")
    ap.add_argument("--trend-index", type=int, default=0)
    ap.add_argument("--skip-post", action="store_true")
    args = ap.parse_args()
    os.makedirs(WORK, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    print("STEP1 trends...")
    trends, src = get_trends(args.geo)
    print(f" trends source={src}: {trends}")
    trend = trends[args.trend_index] if args.trend_index < len(trends) else trends[0]
    print(f" chosen trend: {trend}")
    print("STEP2 youtube topics...")
    vids = get_youtube_topics()
    for v in vids: print(" ", v)
    print("STEP3 script...")
    script, gen = build_script(trend, vids)
    print(f" generator={gen} title={script.get('title')}")
    with open(os.path.join(WORK, f"script_{stamp}.json"), "w", encoding="utf-8") as f:
        json.dump({"trend": trend, "trends_source": src, "youtube": vids, "generator": gen, "script": script}, f, indent=2, ensure_ascii=False)
    print("STEP4 tts...")
    narration = " ".join([script["hook"]] + script["scenes"] + [script["cta"]])
    mp3 = os.path.join(WORK, f"voice_{stamp}.mp3")
    tts(narration, mp3)
    print("STEP5 video render...")
    final = os.path.join(OUTDIR, f"ai_trend_{stamp}.mp4")
    final, dur = render_video(script, mp3, final, stamp)
    print(f" VIDEO={final} dur={dur}s size={os.path.getsize(final)}")
    print("STEP6 caption...")
    cap_lines = [script["title"], "", script["hook"], script.get("cta", "") , "", f"Download SoundWave: {SOUNDWAVE}", "", "#AI #ArtificialIntelligence #TechIndia #Trending #SoundWave #Shorts"]
    caption = "\n".join(cap_lines)
    capf = os.path.join(OUTDIR, f"caption_{stamp}.txt")
    with open(capf, "w", encoding="utf-8") as f: f.write(caption)
    print(caption)
    print("STEP7 copy to OneDrive (Drive folder nahi mila; browser upload manual)...")
    od = r"C:\Users\pc\OneDrive\Hermes_Videos"
    os.makedirs(od, exist_ok=True)
    import shutil; shutil.copy2(final, os.path.join(od, os.path.basename(final)))
    print(f" copied -> {od}")
    result = {"video": final, "caption_file": capf, "duration_s": dur, "trend": trend,
              "script_generator": gen, "trends_source": src, "soundwave": SOUNDWAVE}
    with open(os.path.join(WORK, f"result_{stamp}.json"), "w") as f: json.dump(result, f, indent=2)
    print("STEP8 cleanup intermediates...")
    import glob
    cleaned = 0
    for pat in (f"card_{stamp}_*.png", f"seg_{stamp}_*.mp4", f"silent_{stamp}.mp4",
                f"list_{stamp}.txt", f"voice_{stamp}.mp3"):
        for p in glob.glob(os.path.join(WORK, pat)):
            try: os.remove(p); cleaned += 1
            except OSError: pass
    print(f" cleaned {cleaned} intermediate files (script/result JSON kept)")
    print("RESULT_JSON:" + json.dumps(result))

if __name__ == "__main__":
    main()
