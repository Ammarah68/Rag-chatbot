# Quickstart Guide: Frontend-Backend Integration

## Overview
This guide will help you quickly set up and run the frontend application that connects to the RAG Agent API for querying textbook content with retrieval-augmented generation.

## Prerequisites
- Python 3.9+ (for running the backend)
- Node.js or a web server to serve the frontend (optional, can run directly in browser)
- Access to the backend RAG API (running on localhost:8000)

## Setup Instructions

### 1. Start the Backend Server
First, ensure the backend RAG agent is running:

```bash
cd D:\NewQ-4\Rag-chatbot
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Prepare Frontend Files
The frontend consists of three files that can be created in a `frontend/` directory:

**frontend/index.html**:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>RAG Agent Query Interface</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <h1>RAG Agent Query Interface</h1>

        <div class="query-section">
            <textarea id="queryInput" placeholder="Enter your query here..."></textarea>
            <div class="controls">
                <button id="queryButton">Submit Query</button>
                <div class="params">
                    <label>Top K: <input type="number" id="topK" value="5" min="1" max="20"></label>
                    <label>Min Score: <input type="number" id="minScore" value="0.5" min="0" max="1" step="0.1"></label>
                    <label>Temperature: <input type="number" id="temperature" value="0.7" min="0" max="2" step="0.1"></label>
                </div>
            </div>
        </div>

        <div id="loading" class="loading hidden">Processing your query...</div>
        <div id="error" class="error hidden"></div>

        <div id="response" class="response hidden">
            <h3>Response</h3>
            <div id="answer" class="answer"></div>
            <div id="sources" class="sources"></div>
            <div id="metadata" class="metadata"></div>
        </div>
    </div>

    <script src="script.js"></script>
</body>
</html>
```

**frontend/style.css**:
```css
body {
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 20px;
    background-color: #f5f5f5;
}

.container {
    max-width: 800px;
    margin: 0 auto;
    background: white;
    padding: 20px;
    border-radius: 8px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

h1 {
    color: #333;
    text-align: center;
}

.query-section {
    margin-bottom: 20px;
}

#queryInput {
    width: 100%;
    height: 100px;
    padding: 10px;
    border: 1px solid #ddd;
    border-radius: 4px;
    resize: vertical;
    font-size: 16px;
}

.controls {
    margin-top: 10px;
}

#queryButton {
    background-color: #007bff;
    color: white;
    border: none;
    padding: 10px 20px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 16px;
}

#queryButton:hover {
    background-color: #0056b3;
}

.params {
    margin-top: 10px;
}

.params label {
    margin-right: 15px;
    font-size: 14px;
}

.params input {
    width: 60px;
    padding: 5px;
    border: 1px solid #ddd;
    border-radius: 4px;
}

.loading, .error {
    padding: 10px;
    margin: 10px 0;
    border-radius: 4px;
}

.loading {
    background-color: #fff3cd;
    color: #856404;
}

.error {
    background-color: #f8d7da;
    color: #721c24;
}

.response {
    margin-top: 20px;
    padding: 15px;
    border: 1px solid #ddd;
    border-radius: 4px;
    background-color: #f9f9f9;
}

.answer {
    margin-bottom: 15px;
    line-height: 1.6;
}

.sources {
    margin-top: 15px;
}

.source {
    padding: 10px;
    margin-bottom: 10px;
    background-color: white;
    border: 1px solid #eee;
    border-radius: 4px;
}

.metadata {
    margin-top: 10px;
    font-size: 14px;
    color: #666;
}

.hidden {
    display: none;
}
```

**frontend/script.js**:
```javascript
document.addEventListener('DOMContentLoaded', function() {
    const queryInput = document.getElementById('queryInput');
    const queryButton = document.getElementById('queryButton');
    const topK = document.getElementById('topK');
    const minScore = document.getElementById('minScore');
    const temperature = document.getElementById('temperature');
    const loading = document.getElementById('loading');
    const error = document.getElementById('error');
    const response = document.getElementById('response');
    const answer = document.getElementById('answer');
    const sources = document.getElementById('sources');
    const metadata = document.getElementById('metadata');

    queryButton.addEventListener('click', async function() {
        const query = queryInput.value.trim();
        if (!query) {
            showError('Please enter a query');
            return;
        }

        // Show loading, hide previous results and errors
        loading.classList.remove('hidden');
        error.classList.add('hidden');
        response.classList.add('hidden');

        try {
            const requestBody = {
                query: query,
                top_k: parseInt(topK.value) || 5,
                min_score: parseFloat(minScore.value) || 0.5,
                include_sources: true,
                temperature: parseFloat(temperature.value) || 0.7
            };

            const apiResponse = await fetch('http://localhost:8000/query', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(requestBody)
            });

            if (!apiResponse.ok) {
                const errorData = await apiResponse.json().catch(() => ({}));
                throw new Error(errorData.error || `API error: ${apiResponse.status}`);
            }

            const data = await apiResponse.json();

            // Display the response
            displayResponse(data);
        } catch (err) {
            showError(`Error: ${err.message}`);
        } finally {
            loading.classList.add('hidden');
        }
    });

    function displayResponse(data) {
        // Display the answer
        answer.innerHTML = `<p>${escapeHtml(data.answer)}</p>`;

        // Display sources if available
        sources.innerHTML = '';
        if (data.sources && data.sources.length > 0) {
            const sourcesTitle = document.createElement('h4');
            sourcesTitle.textContent = 'Sources:';
            sources.appendChild(sourcesTitle);

            data.sources.forEach(source => {
                const sourceDiv = document.createElement('div');
                sourceDiv.className = 'source';

                let sourceContent = `<strong>Score: ${source.score.toFixed(3)}</strong><br>`;
                sourceContent += `<em>Source: ${escapeHtml(source.source)}</em><br>`;
                sourceContent += `<p>${escapeHtml(source.content)}</p>`;

                if (source.metadata) {
                    sourceContent += '<details><summary>Metadata</summary>';
                    for (const [key, value] of Object.entries(source.metadata)) {
                        sourceContent += `<strong>${key}:</strong> ${escapeHtml(String(value))}<br>`;
                    }
                    sourceContent += '</details>';
                }

                sourceDiv.innerHTML = sourceContent;
                sources.appendChild(sourceDiv);
            });
        }

        // Display metadata
        metadata.innerHTML = `
            <p><strong>Confidence:</strong> ${(data.confidence || 0).toFixed(3)}</p>
            <p><strong>Query Time:</strong> ${(data.query_time || 0).toFixed(3)} seconds</p>
            <p><strong>Model Used:</strong> ${data.model_used || 'Unknown'}</p>
        `;

        response.classList.remove('hidden');
    }

    function showError(message) {
        error.textContent = message;
        error.classList.remove('hidden');
    }

    function escapeHtml(unsafe) {
        return unsafe
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#039;");
    }
});
```

### 3. Run the Frontend
To run the frontend:

1. Save the three files in a `frontend/` directory
2. Open `frontend/index.html` in a web browser
3. Make sure the backend server is running on `http://localhost:8000`

### 4. Basic Usage
1. Enter a query in the text area
2. Adjust parameters if needed (top_k, min_score, temperature)
3. Click "Submit Query"
4. View the response with answer and sources in the interface

## API Configuration
The frontend is configured to connect to `http://localhost:8000/query` by default. To change this:

1. Edit the URL in `script.js` (the fetch call)
2. Update the server configuration in the API contract if needed

## Troubleshooting
- **CORS Error**: Ensure the backend has CORS configured to allow requests from `file://` or your web server origin
- **Connection Error**: Verify the backend server is running and accessible
- **Empty Response**: Check that the query is not empty and meets validation requirements

## Next Steps
1. Customize the frontend styling to match your application's design
2. Add additional features like query history or favorites
3. Implement authentication if required for production use
4. Add more sophisticated error handling and user feedback