<!DOCTYPE html>
<html lang="en">

<body>

  <h2>OMR Sheet Parser</h2>

  <h3>How to Run</h3>

  <div class="note">
    <strong>Important:</strong> Make sure <strong>Tesseract OCR</strong> and <strong>Poppler</strong> are installed on your system and added to the PATH.
  </div>

  <h4>Backend (FastAPI)</h4>
  <ol>
    <li>Install Python dependencies:
      <pre><code>pip install fastapi uvicorn pillow pytesseract pdf2image opencv-python numpy</code></pre>
    </li>
    <li>Run the backend in the folder where <code>main.py</code> is:
      <pre><code>uvicorn main:app --reload</code></pre>
      <p>Backend runs on <code>http://127.0.0.1:8000</code>.<br>
      Endpoint: <code>POST /parse-omr/</code> to upload a PDF or image.</p>
    </li>
  </ol>

  <h4>Frontend (React)</h4>
  <ol>
    <li>Create a React project:
      <pre><code>npx create-react-app omr-frontend</code></pre>
    </li>
    <li>Replace <code>omr-frontend/src/App.js</code> with the <code>App.js</code> file in main repo.</li>
    <li>Install dependencies:
      <pre><code>cd omr-frontend
npm install axios react-bootstrap bootstrap</code></pre>
    </li>
    <li>Start the frontend:
      <pre><code>npm start</code></pre>
      <p>Frontend runs on <code>http://localhost:3000</code>. Upload PDF or image to see OMR results.</p>
    </li>
  </ol>

  <h4>Input Data Format</h4>
  <p>Input can be a <strong>PDF or image</strong> (PNG, JPG, JPEG, BMP, TIFF). Each student’s answers should look like:</p>
  <pre><code>Roll: 56
Q1: A
Q2: B
Q3: C

Roll: 57
Q1: B
Q2: A
Q3: C</code></pre>
  <p>Multiple roll numbers in a single file are supported. Answers must be in <code>Q&lt;number&gt;: &lt;answer&gt;</code> format, with roll numbers starting with <code>Roll:</code>.</p>

  <h4>Output</h4>
  <p>After uploading, the frontend will display the parsed results like this:</p>
  <img src="https://github.com/anandakumar15/OMR-Sheet-Parser/blob/main/output.png" alt="OMR Output Table" class="output-img">
  <p><em>Replace "output_example.png" with an actual screenshot of your app showing results.</em></p>

</body>
</html>

