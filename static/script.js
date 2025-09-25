// Smooth scrolling and animations
document.addEventListener('DOMContentLoaded', function() {
    // Add smooth scrolling to all links
    const links = document.querySelectorAll('a[href^="#"]');
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Animate cards on scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    // Observe all cards
    const cards = document.querySelectorAll('.disease-card, .stat-card');
    cards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(30px)';
        card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(card);
    });

    // Add floating animation to icons
    const icons = document.querySelectorAll('.card-icon');
    icons.forEach((icon, index) => {
        icon.style.animationDelay = `${index * 0.2}s`;
    });
});

// Form handling functions
async function predictDisease(diseaseType) {
    const form = document.getElementById(`${diseaseType}Form`);
    const formData = new FormData(form);
    const submitBtn = form.querySelector('.predict-btn');
    const resultDiv = document.getElementById('result');
    
    // Show loading state
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<span class="loading"></span> Analyzing...';
    
    // Clear previous results
    resultDiv.innerHTML = '';
    resultDiv.className = 'result-container';
    
    try {
        // Convert FormData to JSON
        const data = {};
        for (let [key, value] of formData.entries()) {
            data[key] = parseFloat(value) || 0;
        }
        
        const response = await fetch(`/predict/${diseaseType}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayResult(result, resultDiv);
        } else {
            throw new Error(result.error || 'Prediction failed');
        }
        
    } catch (error) {
        console.error('Error:', error);
        resultDiv.innerHTML = `
            <div class="result-container result-warning">
                <h3>❌ Error</h3>
                <p>Sorry, there was an error processing your request. Please try again.</p>
                <p><small>${error.message}</small></p>
            </div>
        `;
    } finally {
        // Reset button
        submitBtn.disabled = false;
        submitBtn.innerHTML = 'Get Prediction';
    }
}

function displayResult(result, container) {
    const { prediction, risk_level, confidence } = result;
    
    let resultClass = 'result-info';
    let icon = '🔍';
    let title = 'Analysis Complete';
    
    if (risk_level === 'High Risk' || prediction === 1) {
        resultClass = 'result-warning';
        icon = '⚠️';
        title = 'High Risk Detected';
    } else if (risk_level === 'Low Risk' || prediction === 0) {
        resultClass = 'result-success';
        icon = '✅';
        title = 'Low Risk';
    }
    
    container.innerHTML = `
        <div class="result-container ${resultClass}">
            <h3>${icon} ${title}</h3>
            <p><strong>Prediction:</strong> ${prediction === 1 ? 'Positive' : 'Negative'}</p>
            <p><strong>Risk Level:</strong> ${risk_level}</p>
            ${confidence ? `<p><strong>Confidence:</strong> ${(confidence * 100).toFixed(1)}%</p>` : ''}
            <p><small>⚠️ This is for educational purposes only. Please consult a healthcare professional for medical advice.</small></p>
        </div>
    `;
    
    // Scroll to result
    container.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

// Form validation
function validateForm(formId) {
    const form = document.getElementById(formId);
    const inputs = form.querySelectorAll('input[required], select[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.style.borderColor = '#ff6b6b';
            isValid = false;
        } else {
            input.style.borderColor = 'rgba(255,255,255,0.2)';
        }
    });
    
    return isValid;
}

// Add input event listeners for real-time validation
document.addEventListener('DOMContentLoaded', function() {
    const inputs = document.querySelectorAll('.form-input, .form-select');
    inputs.forEach(input => {
        input.addEventListener('input', function() {
            if (this.value.trim()) {
                this.style.borderColor = '#667eea';
            } else {
                this.style.borderColor = 'rgba(255,255,255,0.2)';
            }
        });
        
        input.addEventListener('focus', function() {
            this.style.borderColor = '#667eea';
        });
        
        input.addEventListener('blur', function() {
            if (!this.value.trim()) {
                this.style.borderColor = 'rgba(255,255,255,0.2)';
            }
        });
    });
});

// Add hover effects to cards
document.addEventListener('DOMContentLoaded', function() {
    const cards = document.querySelectorAll('.disease-card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-15px) scale(1.02)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });
});

// Particle background effect (optional enhancement)
function createParticles() {
    const particleContainer = document.createElement('div');
    particleContainer.style.position = 'fixed';
    particleContainer.style.top = '0';
    particleContainer.style.left = '0';
    particleContainer.style.width = '100%';
    particleContainer.style.height = '100%';
    particleContainer.style.pointerEvents = 'none';
    particleContainer.style.zIndex = '-1';
    document.body.appendChild(particleContainer);
    
    for (let i = 0; i < 50; i++) {
        const particle = document.createElement('div');
        particle.style.position = 'absolute';
        particle.style.width = '2px';
        particle.style.height = '2px';
        particle.style.background = 'rgba(255,255,255,0.1)';
        particle.style.borderRadius = '50%';
        particle.style.left = Math.random() * 100 + '%';
        particle.style.top = Math.random() * 100 + '%';
        particle.style.animation = `float ${3 + Math.random() * 4}s ease-in-out infinite`;
        particle.style.animationDelay = Math.random() * 2 + 's';
        particleContainer.appendChild(particle);
    }
}

// Initialize particles on load
document.addEventListener('DOMContentLoaded', createParticles);