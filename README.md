# AI-AdFlow

AI-AdFlow is a generative AI advertising workflow system.  
It takes a single product image as input and generates marketing assets such as product analysis, campaign copy, posters, banners, lifestyle visuals, and optional video outputs.
This project was developed for the Generative AI for Media coursework.

---

## Live Demo

```text
https://ai-adflow-website.onrender.com
```

Note: The live demo is deployed on Render free tier. The first visit may take 30–60 seconds to wake up.

---

## Features

- Upload a product image through a web interface
- Generate product analysis
- Generate marketing copy
- Generate brand posters and lifestyle visuals
- Generate social banner assets
- Optional video generation support
- Local command-line demo
- FastAPI-based web deployment

---

## Project Structure

```text
ai-adflow/
├── ai_adflow/          # Core AI-AdFlow pipeline modules
├── examples/           # Example product image
├── scripts/            # Utility scripts
├── static/             # Web interface files
├── app.py              # Render-compatible FastAPI web app
├── main.py             # Original FastAPI endpoint
├── run_demo.py         # Local CLI demo
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Setup

This repository does **not** include a real API key for security reasons.

Create a `.env` file:

```bash
copy .env.example .env
```

Then add your own OpenAI API key:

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

---

## Run Locally

Run the pipeline directly:

```bash
python run_demo.py --use-example-kettle --output outputs/test_run
```

Or use your own product image:

```bash
python run_demo.py -i path/to/product.png --output outputs/test_run
```

---

## Run the Web App

Start the local web server:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:8080/
```

---

## Outputs

Generated files are saved in the `outputs/` folder.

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

If video generation is enabled, the system may also produce:

```text
raw_video.mp4
ad_video.mp4
```

---

## Deployment

The project can be deployed on Render as a Web Service.

Recommended Render settings:

```text
Build Command: pip install -r requirements.txt
Start Command: python app.py
```

Required environment variables should be added in Render manually, especially:

```text
OPENAI_API_KEY
OPENAI_TEXT_MODEL
OPENAI_VISION_MODEL
OPENAI_IMAGE_MODEL
ENABLE_VIDEO_GENERATION
```

---

## Notes

For the online demo, video generation is usually disabled to reduce waiting time and avoid timeout issues on the free deployment environment.

The full local pipeline supports more complete generation, including video, when the environment variables are configured correctly.

---

## Author

Huang Langhui

---

## License

This project is for academic coursework and demonstration purposes.
