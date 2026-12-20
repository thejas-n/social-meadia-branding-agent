# Social Media Branding Agent

AI-powered social media content generator using Google Agent Development Kit (ADK), Imagen, Veo, and Text-to-Speech.

## Features

- 🐦 **Twitter Posts** - AI-generated tweets with optimal character count
- 📸 **Instagram Posts** - AI-generated images with captions
- 🎬 **YouTube Videos** - AI-generated videos with audio narration
- 🎵 **TikTok Videos** - Short-form videos with background audio
- ☁️ **GCS Integration** - Automatic upload of all media assets

---

## Prerequisites

- Python 3.9 or higher
- Google Cloud Project with enabled APIs:
  - Vertex AI API
  - Cloud Storage API  
  - Cloud Text-to-Speech API
  - Generative Language API (for Gemini)
- Google Cloud Service Account with appropriate permissions

---

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/thejas-n/social-meadia-branding-agent.git
cd social-meadia-branding-agent
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Google Cloud Credentials

**a) Download Service Account Key:**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Navigate to **IAM & Admin > Service Accounts**
3. Create a new service account or select existing one
4. Grant these roles:
   - `Vertex AI User`
   - `Storage Object Admin`
   - `Cloud Text-to-Speech User`
5. Create and download JSON key file
6. Place the JSON file in the `src/` directory

**Example path:** `src/your-project-id-xxxxx.json`

**b) Set Environment Variable:**
```bash
export GOOGLE_APPLICATION_CREDENTIALS="src/your-project-id-xxxxx.json"
```

### 5. Create `.env` File
Create a `.env` file in the project root:

```bash
touch .env
```

Fill in the following values:
```env
GOOGLE_API_KEY=your_google_ai_api_key_here
GOOGLE_CLOUD_PROJECT=your_project_id_here
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_APPLICATION_CREDENTIALS=src/your-service-account-key.json
```

**Where to get these:**
- `GOOGLE_API_KEY`: Get from [Google AI Studio](https://makersuite.google.com/app/apikey)
- `GOOGLE_CLOUD_PROJECT`: Your GCP project ID
- `GOOGLE_CLOUD_LOCATION`: Region for Vertex AI (use `us-central1`)
- `GOOGLE_APPLICATION_CREDENTIALS`: Path to your service account JSON file

### 6. Create GCS Bucket
```bash
# Create a public bucket for storing generated assets
gsutil mb -p YOUR_PROJECT_ID gs://social-branding-agents-assets

# Make it publicly accessible
gsutil iam ch allUsers:objectViewer gs://social-branding-agents-assets
```

---

## Running the Application

### Start the Server
```bash
source venv/bin/activate  # Activate virtual environment
python src/main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8080 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

### Access the Web UI
Open your browser and navigate to:

**http://localhost:8080**

---

## Usage

1. Select the **"agents"** agent from the dropdown
2. Type your campaign prompt (e.g., "Create a campaign for a new AI productivity tool")
3. Press **Enter** and wait for generation (~2-3 minutes)
4. Receive:
   - Twitter post text
   - Instagram image + caption (with GCS URL)
   - YouTube video + description (with GCS URL)
   - TikTok video + description (with GCS URL)

---

## Project Structure

```
social-media-branding-agent/
├── src/
│   ├── main.py                          # FastAPI server
│   ├── your-project-key.json            # Service account (not in Git)
│   └── agents/
│       ├── agent.py                     # Main orchestrator
│       ├── schemas.py                   # Data models
│       ├── prompt.py                    # Agent prompts
│       ├── twitter_tools.py             # Twitter API tools
│       ├── video_editing_tools.py       # Video assembly
│       └── sub_agents/
│           ├── idea_generation/         # Campaign ideas
│           ├── image_generation/        # Imagen integration
│           ├── video_generation/        # Veo integration
│           └── audio_generation/        # Text-to-Speech
├── .env                                 # Environment variables (not in Git)
├── .gitignore                           # Excludes credentials
├── requirements.txt                     # Python dependencies
├── Dockerfile                           # Container configuration
└── README.md                            # This file
```

---

## Troubleshooting

### Error: API not enabled
```
403 [API_NAME] has not been used in project...
```
**Solution:** Enable the API at the provided URL in the error message.

### Error: Permission denied
```
403 Permission 'storage.buckets.get' denied...
```
**Solution:** Grant your service account the required IAM roles.

### Error: Invalid API key
```
400 API key not valid
```
**Solution:** Generate a new API key from [Google AI Studio](https://makersuite.google.com/app/apikey).

---

## Docker Build and Run

```bash
# Build the image
docker build -t social-media-agent .

# Run the container
docker run -p 8080:8080 \
  -e GOOGLE_API_KEY=your_key \
  -e GOOGLE_CLOUD_PROJECT=your_project \
  -v $(pwd)/src/your-key.json:/app/src/your-key.json \
  social-media-agent
```

---

## Cost Considerations

Approximate costs per generation:
- **Gemini (Idea Generation)**: ~$0.01
- **Imagen (Image Generation)**: ~$0.20–$0.40
- **Veo (Video Generation)**: ~$1.50–$3.00
- **Text-to-Speech (Audio)**: ~$$0.01
- **Total per campaign**: ~$$1.70 – $3.42

---

### Optional X search

TwitterAPI.io has shut down. To enable the agent's `advanced_search` and
`get_user_posts` tools, set `X_SEARCH_PROVIDER=blipbird` and a separate
`BLIPBIRD_API_KEY` in the agent environment. Restart with an empty cursor.
Each call reads one page and live results can incur charges. Remove both
settings to restore the legacy configuration. The disabled trends tool
and the other agents' credentials are unchanged.
