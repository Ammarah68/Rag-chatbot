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