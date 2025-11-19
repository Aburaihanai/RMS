// Admin Color Preview and Live Updates
document.addEventListener('DOMContentLoaded', function() {
    // Color preview functionality
    const primaryColorInput = document.getElementById('id_primary_color');
    const secondaryColorInput = document.getElementById('id_secondary_color');
    
    if (primaryColorInput && secondaryColorInput) {
        const primaryPreview = document.createElement('div');
        primaryPreview.className = 'color-swatch';
        primaryPreview.style.backgroundColor = primaryColorInput.value;
        
        const secondaryPreview = document.createElement('div');
        secondaryPreview.className = 'color-swatch';
        secondaryPreview.style.backgroundColor = secondaryColorInput.value;
        
        const previewContainer = document.createElement('div');
        previewContainer.className = 'color-preview';
        previewContainer.appendChild(primaryPreview);
        previewContainer.appendChild(secondaryPreview);
        
        // Insert after color fields
        const colorFields = primaryColorInput.closest('.form-group');
        if (colorFields) {
            colorFields.appendChild(previewContainer);
        }
        
        // Update preview on color change
        primaryColorInput.addEventListener('input', function() {
            primaryPreview.style.backgroundColor = this.value;
            updateLivePreview();
        });
        
        secondaryColorInput.addEventListener('input', function() {
            secondaryPreview.style.backgroundColor = this.value;
            updateLivePreview();
        });
    }
    
    function updateLivePreview() {
        // Update CSS variables for live preview
        if (primaryColorInput && secondaryColorInput) {
            document.documentElement.style.setProperty('--primary-color', primaryColorInput.value);
            document.documentElement.style.setProperty('--secondary-color', secondaryColorInput.value);
        }
    }
    
    // Bulk operations
    const bulkCheckboxes = document.querySelectorAll('.bulk-select');
    const bulkActions = document.querySelector('.bulk-actions');
    
    if (bulkCheckboxes.length > 0) {
        // Show/hide bulk actions based on selection
        bulkCheckboxes.forEach(checkbox => {
            checkbox.addEventListener('change', updateBulkActions);
        });
        
        function updateBulkActions() {
            const selected = Array.from(bulkCheckboxes).some(cb => cb.checked);
            if (selected) {
                bulkActions.style.display = 'block';
            } else {
                bulkActions.style.display = 'none';
            }
        }
    }
    
    // Image preview in forms
    const imageInputs = document.querySelectorAll('input[type="file"]');
    imageInputs.forEach(input => {
        input.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    // Create or update preview
                    let preview = input.parentNode.querySelector('.image-preview');
                    if (!preview) {
                        preview = document.createElement('div');
                        preview.className = 'image-preview mt-2';
                        input.parentNode.appendChild(preview);
                    }
                    preview.innerHTML = `<img src="${e.target.result}" style="max-width: 200px; max-height: 150px; border-radius: 5px;" />`;
                };
                reader.readAsDataURL(file);
            }
        });
    });
});