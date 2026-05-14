# AI-AdFlow

AI-AdFlow is a generative AI advertising workflow system that creates marketing assets from a single product image.

The project combines a Python-based AI generation pipeline with a web interface. Users can upload a product image, enter basic product information, and generate advertising materials such as posters, banners, lifestyle visuals, campaign copy, and optional video assets.

This project was developed as a Generative AI for Media coursework prototype.

---

## Live Demo

Live website:

```text
https://ai-adflow-website.onrender.com
```

Note: The website is deployed on Render free tier. The first visit may take around 30–60 seconds to wake up.

For the deployed online demo, Cost-Saver mode is recommended to reduce waiting time and avoid timeout issues.

---

## Project Overview

Traditional advertising production often requires multiple tools and manual steps, including product analysis, copywriting, visual design, video editing, and quality checking.

AI-AdFlow explores how generative AI can support an automated advertising workflow. The system takes a product image as input and generates a set of brand-consistent advertising outputs.

The pipeline includes:

```text
Product Image Upload
        ↓
Product Analysis
        ↓
Campaign Planning
        ↓
Copywriting Generation
        ↓
Image Asset Generation
        ↓
Optional Video Generation
        ↓
Audio / Voiceover Support
        ↓
Asset Assembly
        ↓
Quality Checking
        ↓
Web Presentation
```

---

## Key Features

- Product image upload through a web interface
- Multimodal product analysis
- AI-generated marketing copy
- Brand poster generation
- Story / lifestyle poster generation
- Lifestyle scene generation
- Social banner generation
- Optional Sora video generation
- Optional TTS voiceover generation
- Quality checking for generated assets
- Local CLI demo support
- FastAPI web deployment support

---

## Directory Layout

```text
ai-adflow/
│
├── ai_adflow/
│   ├── __init__.py
│   ├── config.py              # Load all runtime settings from .env
│   ├── exceptions.py
│   ├── logging_utils.py
│   ├── schemas.py             # ProductProfile / GenerationPlan / QualityReport
│   ├── utils_io.py
│   ├── product_analyzer.py    # Multimodal product parsing → product_profile.json
│   ├── copywriter.py          # Three copy variants + multiple prompt types
│   ├── image_generator.py     # OpenAI image generation/editing
│   ├── video_generator.py     # Video stage entry point
│   ├── audio_generator.py     # TTS voiceover generation
│   ├── assembler.py           # Poster text/logo overlay and video composition
│   ├── quality_checker.py     # Multimodal consistency and layout quality checks
│   ├── pipeline.py            # run_adflow() orchestration
│   │
│   └── providers/
│       ├── video_base.py      # VideoGenerationProvider protocol
│       └── openai_sora.py     # OpenAI Sora implementation
│
├── static/
│   ├── index.html             # Web interface
│   ├── script.js              # Frontend API call logic
│   ├── style.css              # Website styling
│   └── adflow/                # Optional static demo assets
│
├── examples/                  # Demo inputs; run_demo creates kettle.png if missing
├── uploads/                   # Uploaded files at runtime
├── outputs/                   # Generated outputs at runtime
│
├── app.py                     # Render-compatible FastAPI web app
├── main.py                    # Original FastAPI POST /generate entry point
├── run_demo.py                # Local CLI demo
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Quick Start

### 1. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the environment file

```bash
copy .env.example .env
```

Then edit `.env` and set your API key and runtime options.

Important:

```text
Do not upload .env to GitHub.
```

Make sure `.gitignore` includes:

```gitignore
.env
.venv/
__pycache__/
*.pyc
uploads/
outputs/
```

---

## Local CLI Demo

Run the pipeline directly:

```bash
python run_demo.py -i D:\path\to\your_product.png --output outputs\demo_run
```

Example:

```bash
python run_demo.py -i examples\kettle.png --output outputs\demo_run
```

Generated files will be saved inside:

```text
outputs/demo_run
```

---

## Start the Web App Locally

For the Render-compatible web app, run:

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:8080/
```

The web interface allows the user to upload a product image and run the Project1 AI-AdFlow pipeline through the browser.

---

## Original FastAPI Server

The original API entry point can also be started with:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The original endpoint is:

```text
POST /generate
```

Request type:

```text
multipart/form-data
```

Fields:

| Field | Required | Description |
|------|----------|-------------|
| `product_name` | Yes | Name of the product |
| `brand_name` | No | Brand name |
| `output_dir` | Yes | Writable output directory on the server |
| `product_image` | No | Product image file |
| `logo` | No | Brand logo file |

---

## Web App Endpoint

The deployed web app uses:

```text
POST /api/generate
```

This endpoint is used by `static/script.js`.

It accepts:

| Field | Required | Description |
|------|----------|-------------|
| `image` | Yes | Uploaded product image |
| `product_name` | No | Product name shown in the interface |

The backend saves the uploaded image, calls `run_demo.py`, and returns generated output file URLs to the frontend.

---

## Cost-Saver Mode

Cost-Saver mode is controlled by:

```env
COST_SAVER_MODE=true
```

This mode is recommended for the deployed online demo because it reduces API cost, waiting time, and the risk of server timeout.

In `config.py`, Cost-Saver mode forces or encourages the following behaviour:

- TTS and BGM are disabled.
- Sora video generation is disabled by default when unset.
- To test video generation in Cost-Saver mode, set `ENABLE_VIDEO_GENERATION=true` explicitly.
- Image generation uses `OPENAI_IMAGE_N=1`.
- Vertical video export paths are skipped.
- Multi-size exports are disabled by default.
- Quality checks are limited to lightweight outputs.
- Prompt length should be limited with `PROMPT_MAX_CHARS`, for example `300`.
- If `copywriter` raises a JSON parse error, the model output may have been truncated. Increase `OPENAI_MAX_OUTPUT_TOKENS_COPYWRITER` to around `1200–2048`.

Recommended online demo configuration:

```env
COST_SAVER_MODE=true
ENABLE_VIDEO_GENERATION=false
ENABLE_TTS=false
ENABLE_BGM=false
QUALITY_CHECK_VIDEO=false
QUALITY_CHECK_POSTER_B=false
QUALITY_CHECK_LIFESTYLE=false
OPENAI_IMAGE_SIZE=512x512
OPENAI_IMAGE_QUALITY=low
OPENAI_IMAGE_N=1
PROMPT_MAX_CHARS=300
```

For full local production testing, set:

```env
COST_SAVER_MODE=false
ENABLE_VIDEO_GENERATION=true
```

---

## Outputs

### Full Mode Outputs

| File | Description |
|------|-------------|
| `poster_a_final.png` | Brand-focused poster with copy and CTA overlay |
| `poster_b_final.png` | Story / lifestyle poster with copy and CTA overlay |
| `lifestyle.png` | Lifestyle scene without text overlay |
| `banner_final.png` | Landscape social banner |
| `ad_video.mp4` | Final edited composite video |
| `raw_video.mp4` | Raw Sora video output |
| `product_profile.json` | Product analysis result |
| `generation_plan.json` | Copywriting and generation prompts |
| `quality_report.json` | Quality checking result |
| `intermediate/*.json` | Per-step intermediate JSON files |

### Cost-Saver Mode Outputs

In Cost-Saver mode, some final files may use test-oriented names such as:

```text
poster_a_final_test.png
poster_b_final_test.png
banner_final_test.png
```

The pipeline still writes intermediate JSON files for debugging and evaluation.

If video generation is disabled, `ad_video.mp4` and `raw_video.mp4` may not be produced.

---

## Environment Variables

All model names, image settings, video settings, export settings, runtime settings, and token budgets are configured through `.env`.

Example:

```env
# --- Core ---
OPENAI_API_KEY=YOUR_OPENAI_API_KEY_HERE

# Start with cost-saver profile. Set to false for full production quality.
COST_SAVER_MODE=true

# --- Models ---
OPENAI_TEXT_MODEL=gpt-5.4-nano
OPENAI_VISION_MODEL=gpt-5.4-mini
OPENAI_VISION_FALLBACK_MODEL=gpt-5.4-mini
OPENAI_IMAGE_MODEL=gpt-image-1-mini
OPENAI_VIDEO_MODEL=sora-2
OPENAI_TTS_MODEL=gpt-4o-mini-tts

# --- Image generation ---
OPENAI_IMAGE_SIZE=512x512
OPENAI_IMAGE_SIZE_FALLBACKS=1024x1024,auto
OPENAI_IMAGE_QUALITY=low
OPENAI_IMAGE_N=1

# --- Video generation ---
ENABLE_VIDEO_GENERATION=false
OPENAI_VIDEO_SIZE=1280x720
OPENAI_VIDEO_SECONDS=12
OPENAI_VIDEO_SECONDS_FALLBACKS=16,8,4
OPENAI_VIDEO_TRIM_OUTPUT_SECONDS=12
VIDEO_MAX_OUTPUT_SECONDS=12
VIDEO_VOICEOVER_TAIL_PAD_SEC=0.4
OPENAI_VIDEO_POLL_INTERVAL_SEC=10
ENABLE_PORTRAIT_VIDEO_EXPORTS=false

# --- Text-to-speech and background music ---
ENABLE_TTS=false
ENABLE_BGM=false
TTS_VOICE=alloy
BGM_AUDIO_PATH=
BGM_VOLUME=0.12

# --- Prompt and token budgets ---
PROMPT_MAX_CHARS=300
OPENAI_MAX_OUTPUT_TOKENS_ANALYZER=512
OPENAI_MAX_OUTPUT_TOKENS_COPYWRITER=1536
OPENAI_MAX_OUTPUT_TOKENS_QUALITY=2048

# --- Export settings ---
EXPORT_POSTER_9_16=false
EXPORT_POSTER_1_1=false
EXPORT_BANNER_16_9=false
EXPORT_SIZE_POSTER_9_16=1080x1920
EXPORT_SIZE_POSTER_1_1=1080x1080
EXPORT_SIZE_BANNER_16_9=1920x1080

# --- Quality checker toggles ---
QUALITY_CHECK_VIDEO=false
QUALITY_CHECK_POSTER_B=false
QUALITY_CHECK_LIFESTYLE=false

# --- Runtime ---
LOG_LEVEL=INFO
OPENAI_TIMEOUT_SEC=900
ASSEMBLER_FONT_PATH=
ASSEMBLER_MARGIN_PX=48
VIDEO_EXPORT_FPS=24
```

---

## Render Deployment

The project is deployed as a Render Web Service.

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
python app.py
```

Alternative start command:

```bash
uvicorn app:app --host 0.0.0.0 --port $PORT
```

### Required Render Environment Variables

At minimum, add the following variables in Render:

```text
OPENAI_API_KEY
COST_SAVER_MODE
OPENAI_TEXT_MODEL
OPENAI_VISION_MODEL
OPENAI_VISION_FALLBACK_MODEL
OPENAI_IMAGE_MODEL
OPENAI_VIDEO_MODEL
OPENAI_TTS_MODEL
ENABLE_VIDEO_GENERATION
ENABLE_TTS
ENABLE_BGM
```

For a faster online demo, use:

```text
COST_SAVER_MODE=true
ENABLE_VIDEO_GENERATION=false
ENABLE_TTS=false
ENABLE_BGM=false
```

After changing environment variables, redeploy the service:

```text
Manual Deploy → Deploy latest commit
```

---

## Notes on Online Performance

The Render free tier may be slow, especially on the first visit.

Video generation can take a long time and may cause timeout issues in online deployment. For this reason, the deployed demo is recommended to run in Cost-Saver mode with video generation disabled.

The full local Project1 pipeline can still support video generation when the environment is configured correctly.

---

## Security Notes

Never commit API keys to GitHub.

Do not upload `.env`.

If an API key is accidentally exposed, delete it immediately and create a new one.

Use Render Environment Variables for deployment secrets.

---

## Limitations

This project is a functional prototype rather than a production advertising platform.

Current limitations include:

- Online generation speed depends on Render and API response time.
- Render free tier may sleep after inactivity.
- Video generation is slow and may be disabled online.
- Generated assets may require human review.
- Long-term cloud storage for generated files is not implemented.
- The project currently focuses on single-product workflows.

---

## Future Development

Possible future improvements include:

- Cloud storage for generated assets
- User accounts and saved campaigns
- Brand style memory
- More export formats for social media platforms
- Batch generation for multiple products
- Editable poster layouts
- More advanced quality scoring
- Improved video generation and editing
- Better progress indicators during generation
- Deployment to a more powerful production server

---

## Academic Context

This project demonstrates:

- Generative AI workflow design
- AI-assisted media production
- Multimodal product analysis
- Automated advertising asset generation
- Web deployment of an interactive AI prototype
- Modular pipeline architecture for media applications

---

## Author

Huang Langhui

---

## License

This project is for academic coursework and demonstration purposes.
