document.addEventListener('DOMContentLoaded', () => {
    const diagnosisForm = document.getElementById('diagnosis-form');
    const loading = document.getElementById('loading');
    const aiResult = document.getElementById('ai-result');

    diagnosisForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const payload = {
            crop_name: document.getElementById('crop-input').value.trim(),
            problem_name: document.getElementById('problem-input').value.trim(),
            additional_info: document.getElementById('additional-info').value.trim()
        };

        loading.classList.remove('hidden');
        aiResult.classList.add('hidden');

        try {
            const response = await fetch('/api/diagnose', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            const data = await response.json();
            loading.classList.add('hidden');

            if (data.status === 'success') {
                aiResult.style.backgroundColor = '#e8f5e9';
                aiResult.style.borderLeftColor = '#2e7d32';
                aiResult.innerHTML = `<h3>Advice for ${data.crop} (${data.problem})</h3><pre>${data.advice}</pre>`;
                aiResult.classList.remove('hidden');
            } else {
                // Render error inside page element instead of popup alert
                aiResult.style.backgroundColor = '#ffebee';
                aiResult.style.borderLeftColor = '#d32f2f';
                aiResult.innerHTML = `<h3 style="color:#d32f2f;">Configuration Error</h3><p>${data.message}</p>`;
                aiResult.classList.remove('hidden');
            }
        } catch (err) {
            loading.classList.add('hidden');
            aiResult.style.backgroundColor = '#ffebee';
            aiResult.style.borderLeftColor = '#d32f2f';
            aiResult.innerHTML = `<h3 style="color:#d32f2f;">Network Error</h3><p>Could not connect to backend server.</p>`;
            aiResult.classList.remove('hidden');
        }
    });
});