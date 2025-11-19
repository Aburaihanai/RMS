// Contact Form AJAX Submission
document.addEventListener('DOMContentLoaded', function() {
    const contactForm = document.getElementById('contactForm');
    
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(contactForm);
            const submitBtn = contactForm.querySelector('button[type="submit"]');
            const submitText = submitBtn.querySelector('.submit-text');
            const loadingSpinner = submitBtn.querySelector('.loading-spinner');
            const formMessage = document.getElementById('formMessage');
            
            // Show loading state
            submitText.style.display = 'none';
            loadingSpinner.style.display = 'inline-block';
            submitBtn.disabled = true;
            
            // Clear previous messages
            if (formMessage) {
                formMessage.innerHTML = '';
                formMessage.className = 'mt-3';
            }
            
            fetch(contactForm.action, {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                }
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    // Success message
                    if (formMessage) {
                        formMessage.innerHTML = `
                            <div class="alert alert-success alert-dismissible fade show">
                                ${data.message}
                                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                            </div>
                        `;
                    }
                    contactForm.reset();
                } else {
                    // Error message
                    if (formMessage) {
                        formMessage.innerHTML = `
                            <div class="alert alert-danger alert-dismissible fade show">
                                ${data.error}
                                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                            </div>
                        `;
                    }
                }
            })
            .catch(error => {
                console.error('Error:', error);
                if (formMessage) {
                    formMessage.innerHTML = `
                        <div class="alert alert-danger alert-dismissible fade show">
                            An error occurred. Please try again.
                            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                        </div>
                    `;
                }
            })
            .finally(() => {
                // Reset button state
                submitText.style.display = 'inline-block';
                loadingSpinner.style.display = 'none';
                submitBtn.disabled = false;
            });
        });
    }
});