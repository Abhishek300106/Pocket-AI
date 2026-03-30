from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse, HTMLResponse
import shutil
import os

from modules.main_pipeline import generate_ppt_from_audio

# -----------------------------
# App setup
# -----------------------------
app = FastAPI(title="Audio to PPT Generator")

# -----------------------------
# Folder setup
# -----------------------------
UPLOAD_FOLDER = "data/input_audio"
OUTPUT_FOLDER = "data/output"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# -----------------------------
# Serve frontend HTML directly
# -----------------------------
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Audio to PPT Generator</title>
    <style>
        /* Reset default styles */
        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #6B73FF, #000DFF);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .container {
            background: white;
            border-radius: 20px;
            padding: 40px 60px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.2);
            text-align: center;
            width: 400px;
        }

        h1 {
            margin-bottom: 20px;
            font-size: 28px;
            color: #333;
        }

        p {
            margin-bottom: 30px;
            color: #555;
        }

        input[type=file] {
            padding: 10px;
            border-radius: 8px;
            border: 1px solid #ccc;
            width: 100%;
            margin-bottom: 20px;
        }

        button {
            background: #6B73FF;
            color: white;
            border: none;
            padding: 12px 25px;
            font-size: 16px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        button:hover {
            background: #000DFF;
            transform: translateY(-2px);
        }

        #status {
            margin-top: 20px;
            font-weight: bold;
            min-height: 24px;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Audio to PPT Generator</h1>
    <p>Upload your audio file (wav/mp3/mp4) and get a PPT summary.</p>
    <input type="file" id="audioFile" accept=".wav,.mp3,.mp4" /><br>
    <button onclick="uploadFile()">Generate PPT</button>
    <div id="status"></div>
</div>

<script>
async function uploadFile() {
    const statusDiv = document.getElementById("status");
    statusDiv.style.color = "black";
    statusDiv.textContent = "Uploading and processing... ⏳";

    const fileInput = document.getElementById("audioFile");
    const file = fileInput.files[0];
    if (!file) { 
        statusDiv.style.color = "red"; 
        statusDiv.textContent = "Please select a file!"; 
        return; 
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
        const response = await fetch("/upload", { method: "POST", body: formData });
        if (!response.ok) throw new Error(`Server error: ${response.status}`);

        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "generated_ppt.pptx";
        document.body.appendChild(a);
        a.click();
        a.remove();

        statusDiv.style.color = "green";
        statusDiv.textContent = "✅ PPT generated and downloaded!";
    } catch (error) {
        statusDiv.style.color = "red";
        statusDiv.textContent = "❌ Failed: " + error;
        console.error(error);
    }
}
</script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    return HTML_CONTENT

# -----------------------------
# Upload API
# -----------------------------
@app.post("/upload")
async def upload_audio(file: UploadFile = File(...)):
    # Save uploaded file
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Run your pipeline
        ppt_path, transcript_path, summary_path = generate_ppt_from_audio(
            file_path, output_folder=OUTPUT_FOLDER
        )

        # Return PPT file
        return FileResponse(
            ppt_path,
            media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            filename="generated_ppt.pptx"
        )
    except Exception as e:
        return {"error": str(e)}