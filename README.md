# AI-AdFlow

AI-AdFlow is a generative AI advertising workflow system that creates marketing assets from a single product image.

The system takes a product image as input and generates product analysis, campaign copy, posters, banners, lifestyle visuals, and optional video outputs.

This project was developed for the **Generative AI for Media** coursework.

---

## Live Demo

```text
https://ai-adflow-website.onrender.com
```

Note: The live demo is deployed on Render free tier. The first visit may take around 30–60 seconds to wake up.

The deployed version uses a cost-saver configuration to reduce waiting time and avoid timeout issues.

---

## Features

- Product image analysis
- AI-generated marketing copy
- Brand poster generation
- Lifestyle poster generation
- Product scene image generation
- Social media banner generation
- Optional Sora video generation
- Optional TTS voiceover generation
- Quality checking for generated assets
- Local command-line demo
- FastAPI API endpoint

---

## Project Structure

```text
ai-adflow/
├── ai_adflow/          # Core AI-AdFlow pipeline modules
├── examples/           # Example product image
├── scripts/            # Utility scripts
├── kettle_product.png  # Example product image
├── main.py             # FastAPI POST /generate endpoint
├── run_demo.py         # Local CLI demo
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Setup

This repository does **not** include a real OpenAI API key for security reasons.

Create a `.env` file from `.env.example`:

```bash
copy .env.example .env
```

Then edit `.env` and add your own OpenAI API key:

```env
OPENAI_API_KEY=YOUR_OPENAI_API_KEY_HERE
```

Recommended fast demo settings:

```env
COST_SAVER_MODE=true
ENABLE_VIDEO_GENERATION=false
ENABLE_TTS=false
ENABLE_BGM=false
```

Do not upload `.env` to GitHub.

---

## Run the Pipeline Locally

Run with the built-in example kettle image:

```bash
python run_demo.py --use-example-kettle --output outputs/test_run
```

Run with your own product image:

```bash
python run_demo.py -i path/to/product.png --output outputs/test_run
```

Generated outputs will be saved in:

```text
outputs/test_run
```

Typical outputs include:

```text
product_profile.json
generation_plan.json
poster_a_final_test.png
poster_b_final_test.png
banner_final_test.png
lifestyle.png
quality_report.json
```

If video generation is enabled, the system may also generate:

```text
raw_video.mp4
ad_video.mp4
```

---

## Run the FastAPI Server Locally

Start the API server:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The main endpoint is:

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
| `product_name` | Yes | Product name |
| `brand_name` | No | Brand name |
| `output_dir` | Yes | Writable output directory |
| `product_image` | No | Product image file |
| `logo` | No | Optional brand logo |

---

## Cost-Saver Mode

Cost-Saver mode is designed for faster and cheaper testing.

Recommended settings:

```env
COST_SAVER_MODE=true
ENABLE_VIDEO_GENERATION=false
ENABLE_TTS=false
ENABLE_BGM=false
OPENAI_IMAGE_SIZE=512x512
OPENAI_IMAGE_QUALITY=low
OPENAI_IMAGE_N=1
```

In this mode, the pipeline focuses on generating static advertising assets and disables slower or more expensive steps such as Sora video generation and TTS.

For full local testing, video generation can be enabled by setting:

```env
ENABLE_VIDEO_GENERATION=true
```

---

## Deployment Notes

The live demo is hosted on Render.

The deployed version reads the OpenAI API key from Render environment variables. The API key is not included in this repository.

For the online demo, video generation is usually disabled to reduce waiting time and avoid timeout issues on the free deployment environment.

---

## Security Notes

Never commit API keys to GitHub.

The `.env` file is ignored by Git and should stay local.

If an API key is accidentally exposed, delete it immediately and create a new one.

---

## Limitations

This project is a functional prototype rather than a production advertising platform.

Current limitations include:

- Online generation speed depends on API response time and server performance.
- Render free tier may sleep after inactivity.
- Video generation can be slow and may be disabled online.
- Generated assets may require human review before commercial use.
- Long-term cloud storage for generated files is not implemented.

---

## Future Development

Possible future improvements include:

- Cloud storage for generated assets
- User accounts and saved campaigns
- Brand style memory
- More export formats for social media platforms
- Batch generation for multiple products
- Editable poster layouts
- More advanced quality checking
- Improved video generation and editing
- Better progress indicators during generation

---

## Author

Huang Langhui

---

## License

This project is for academic coursework and demonstration purposes.
