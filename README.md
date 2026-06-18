# Secretaria Currículo

A **Python CLI tool** that automates the adaptation of your résumé and generates a tailored cover letter for a given job posting using generative AI. It parses a Markdown CV, fetches or accepts a job description, and produces PDF outputs ready for submission.

---

## 📦 Tech Stack

- **Python 3.11+**
- **Virtual Environment (`venv` )** for isolation
- **Google Generative AI** (via `google-genai` library) for text generation
- **WeasyPrint** to convert Markdown to PDF
- **BeautifulSoup** for HTML parsing
- **Requests** for HTTP calls
- **dotenv** for environment variable management

---

## 🛠 Prerequisites

1. **Python** (>=3.11) installed on your machine. Verify with:
   ```bash
   python3 --version
   ```
2. **Git** (optional, for cloning the repo).
3. An **API key** for the Google Generative AI service (set in `.env`).

---

## 🚀 Quick Start

```bash
# 1. Clone the repository (if you haven't already)
git clone https://github.com/your-username/secretaria-curriculo.git
cd secretaria-curriculo

# 2. Create a virtual environment
python3 -m venv venv

# 3. Activate the virtual environment
# macOS / Linux:
source venv/bin/activate
# Windows (PowerShell):
# .\venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 5. Configure environment variables
cp .env.example .env   # if an example exists; otherwise, create .env manually
# Edit .env and add your GOOGLE_GENAI_API_KEY=

# 6. Run the tool
python main.py --cv path/to/your_cv.md --job_url "https://example.com/job-listing"
# Or provide the job description directly:
python main.py --cv path/to/your_cv.md --job_text "Full job description here..."
```

The script will:
1. Load your CV markdown.
2. Retrieve the job description (via URL or raw text).
3. Use the AI model to adapt your CV and craft a cover letter.
4. Convert both outputs to PDF and store them in the `output/` directory.

---

## ⚙️ Detailed Usage

### Command‑line arguments
| Argument | Required? | Description |
|----------|-----------|-------------|
| `--cv` | **Yes** | Path to your résumé in Markdown format. |
| `--job_url` | **No** | URL of the job posting to scrape. |
| `--job_text` | **No** | Full job description as plain text (use instead of `--job_url`). |
| `--output_dir` | No | Directory where generated PDFs are saved (default: `output`). |

> **Note:** Provide either `--job_url` **or** `--job_text`. Supplying both will prioritize `--job_url`.

### Environment variables (`.env`)
```
GOOGLE_GENAI_API_KEY=your‑google‑genai‑api‑key-here
```
The key is required for the `google-genai` client to interact with the model.

---

## 🗂 Project Structure
```
├── .env                # Environment variables (create from example)
├── .gitignore
├── main.py             # Entry point CLI script
├── requirements.txt    # Python dependencies
├── src/
│   ├── __init__.py
│   ├── agent.py       # Core agent handling AI interactions
│   └── pdf_utils.py   # Markdown → PDF conversion helpers
├── output/            # Generated PDFs (created at runtime)
└── venv/              # Virtual environment (generated locally)
```

---

## 🧪 Testing

A minimal test suite is included in `test_pipeline.py`. Run it with:
```bash
python -m unittest discover -s . -p "*_test.py"
```
(Adjust the pattern if you add more tests.)

---

## 🐛 Troubleshooting

- **Missing API key** – Ensure the `GOOGLE_GENAI_API_KEY` variable is present in `.env` and that the file is loaded (the script prints a helpful error if the key is absent).
- **Virtual environment activation fails** – Verify you are using the correct shell activation command for your OS.
- **WeasyPrint errors** – On Linux you may need additional system packages:
  ```bash
  sudo apt-get install libpango-1.0-0 libcairo2 libffi-dev libgdk-pixbuf2.0-0
  ```
- **Job description parsing fails** – Check that the URL points to a publicly accessible HTML page. If the site blocks bots, use `--job_text` instead.

---

## 📄 License

This project is licensed under the MIT License – see the `LICENSE` file for details.

---

## 🙋‍♂️ Contributing

Feel free to open issues or submit pull requests. Follow the existing code style and run the test suite before pushing changes.
