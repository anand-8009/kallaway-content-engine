# Whiteboard Storyboard JSON Schema Reference

## Top-Level `campaign_bundle.json`

```json
{
  "campaign": "2026-12-25-stop-building-ai-agents",
  "thumbnails": [
    {
      "filename": "thumb_yt_variant_a.png",
      "spec": {
        "width": 1280,
        "height": 720,
        "theme": "dark_blueprint",
        "leftLabel": "AI AGENT",
        "leftMetric": "47s · FAILED",
        "rightLabel": "3-STEP WORKFLOW",
        "rightMetric": "3.2s · $0.01",
        "steps": ["TRIGGER", "AI JSON", "ROUTER"],
        "punchline": "STOP OVERBUILDING"
      }
    }
  ],
  "videos": [
    {
      "id": "yt_short_1",
      "category": "youtube_shorts",
      "filename": "yt_short_1.mp4",
      "storyboard": {
        "width": 1080,
        "height": 1920,
        "theme": "classic_whiteboard",
        "brandTag": "5-MIN AI BUILD",
        "voice": "am_michael",
        "speed": 1.07,
        "showCaptions": true,
        "showPen": true,
        "scenes": []
      }
    }
  ]
}
```

## Available Visual Themes
- `classic_whiteboard` — Crisp warm-white dry-erase surface (`#FAF9F6`), subtle engineering grid, realistic hand-drawn ink wobble filter, dark charcoal + cobalt/emerald/crimson markers, live animated marker pen tip.
- `dark_blueprint` — Deep charcoal slate grid (`#0B1120`) with glowing cyan, emerald, crimson, and amber markers.

## Available Local English Voices (Kokoro-82M ONNX)
- `am_michael` *(default)* — Crisp, authoritative American male tech/creator voice
- `am_fenrir` — Deep, bold, high-contrast storytelling voice
- `am_adam` — Warm, conversational explainer voice
- `af_heart` — Expressive, natural American female voice
- `bf_emma` — Crisp British female explainer voice

## Available Procedural Local SFX (`sfx` field per scene)
`race` | `chime` | `error` | `bass` | `whoosh` | `click` | `pop`

## The 8 Storytelling Scene Layouts

1. **`split_race`** — Side-by-side / vertical race (chaotic red agent loop vs. clean 3-node workflow + live animated timers + `FAILED` / `DONE` stamps).
   - Fields: `headline`, `leftTitle`, `leftSec`, `leftBadge`, `rightTitle`, `rightSteps[]`, `rightSec`, `rightBadge`
2. **`math_crash`** — Hand-sketched multiplication equation + animated dropping reliability gauge bar.
   - Fields: `headline`, `terms[]`, `resultLabel`, `captionNote`
3. **`flow_diagram`** — Progressive 3-to-4 node sketched workflow pipeline with icons, badges, and animated connectors.
   - Fields: `headline`, `subtitle`, `highlightIndex` (`-1` for all, or `0`/`1`/`2`), `nodes: [{icon, title, detail, badge}]`
4. **`prompt_stack`** — 3 stacked architecture layers + dark structured JSON output preview.
   - Fields: `headline`, `layers: [{tag, title, desc}]`, `jsonLines[]`
5. **`benchmark_bars`** — Animated Manual vs. Agent vs. Workflow comparison bars.
   - Fields: `headline`, `bars: [{label, value, pct, note}]`
6. **`decision_tree`** — Animated 3-Question Whiteboard Decision Checklist.
   - Fields: `headline`, `questions: [{num, q, ans}]`
7. **`story_sketch`** — Versatile illustrated whiteboard storytelling card (sketched icon + 2–3 animated takeaway boxes).
   - Fields: `headline`, `icon` (`robot`|`bolt`|`brain`|`router`|`lock`|`mail`|`dollar`|`shield`|`warning`|`spark`), `iconCaption`, `color` (`accent`|`good`|`bad`|`warn`), `points[]`
8. **`cta_card`** — High-converting closing whiteboard CTA / DM keyword box with animated arrow.
   - Fields: `headline`, `subtitle`, `ctaBadge`
