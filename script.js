document.addEventListener('DOMContentLoaded', function() {
    const generateBtn = document.getElementById('generateBtn');
    const categorySelect = document.getElementById('category');
    const promptTextarea = document.getElementById('prompt');
    const numIdeasSlider = document.getElementById('numIdeas');
    const rangeValue = document.querySelector('.range-value');
    const loading = document.getElementById('loading');
    const ideasContainer = document.getElementById('ideasContainer');
    const resultsSection = document.getElementById('resultsSection');

    // Update range value display
    numIdeasSlider.addEventListener('input', function() {
        rangeValue.textContent = this.value;
    });

    // Generate ideas button click handler
    generateBtn.addEventListener('click', async function() {
        const category = categorySelect.value;
        const prompt = promptTextarea.value.trim();
        const numIdeas = parseInt(numIdeasSlider.value);

        // Show loading state
        showLoading();
        
        try {
            const response = await fetch('/api/business-ideas/generate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    category: category,
                    prompt: prompt,
                    num_ideas: numIdeas
                })
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            
            if (data.success) {
                displayIdeas(data.ideas);
            } else {
                throw new Error(data.error || 'Failed to generate ideas');
            }
        } catch (error) {
            console.error('Error generating ideas:', error);
            showError('Failed to generate ideas. Please try again.');
        }
    });

    function showLoading() {
        loading.classList.add('show');
        ideasContainer.classList.remove('show');
        generateBtn.disabled = true;
        generateBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Generating...';
    }

    function hideLoading() {
        loading.classList.remove('show');
        generateBtn.disabled = false;
        generateBtn.innerHTML = '<i class="fas fa-magic"></i> Generate Ideas';
    }

    function displayIdeas(ideas) {
        hideLoading();
        
        // Clear previous results
        ideasContainer.innerHTML = '';
        
        // Create idea cards
        ideas.forEach((idea, index) => {
            const ideaCard = createIdeaCard(idea, index + 1);
            ideasContainer.appendChild(ideaCard);
        });
        
        // Show results
        ideasContainer.classList.add('show');
        
        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }

    function createIdeaCard(idea, number) {
        const card = document.createElement('div');
        card.className = 'idea-card';
        
        card.innerHTML = `
            <div class="idea-header">
                <div class="idea-number">${number}</div>
                <div class="idea-category">${idea.category}</div>
            </div>
            <div class="idea-text">${idea.idea}</div>
        `;
        
        return card;
    }

    function showError(message) {
        hideLoading();
        
        ideasContainer.innerHTML = `
            <div class="error-message" style="
                background: #fee;
                color: #c33;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
                border: 1px solid #fcc;
            ">
                <i class="fas fa-exclamation-triangle" style="margin-right: 10px;"></i>
                ${message}
            </div>
        `;
        
        ideasContainer.classList.add('show');
    }

    // Add some interactive effects
    generateBtn.addEventListener('mouseenter', function() {
        if (!this.disabled) {
            this.style.transform = 'translateY(-2px)';
        }
    });

    generateBtn.addEventListener('mouseleave', function() {
        if (!this.disabled) {
            this.style.transform = 'translateY(0)';
        }
    });

    // Add enter key support for textarea
    promptTextarea.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' && e.ctrlKey) {
            generateBtn.click();
        }
    });
});
const response = await fetch('/api/business-ideas/generate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ category, prompt, num_ideas: numIdeas })
});

