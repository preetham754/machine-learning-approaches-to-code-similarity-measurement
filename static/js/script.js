// Code Similarity Detector - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transition = 'opacity 0.5s ease';
            setTimeout(() => alert.remove(), 500);
        }, 5000);
    });

    // File upload drag and drop
    const dropZone = document.getElementById('fileDropZone');
    if (dropZone) {
        const fileInput = document.getElementById('codeFile');
        
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            dropZone.addEventListener(eventName, preventDefaults, false);
        });

        function preventDefaults(e) {
            e.preventDefault();
            e.stopPropagation();
        }

        ['dragenter', 'dragover'].forEach(eventName => {
            dropZone.addEventListener(eventName, () => {
                dropZone.style.borderColor = '#26de81';
                dropZone.style.background = 'rgba(38, 222, 129, 0.1)';
            });
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropZone.addEventListener(eventName, () => {
                dropZone.style.borderColor = '#20bf6b';
                dropZone.style.background = 'rgba(255, 255, 255, 0.7)';
            });
        });

        dropZone.addEventListener('drop', handleDrop);

        function handleDrop(e) {
            const dt = e.dataTransfer;
            const files = dt.files;
            fileInput.files = files;
            updateFileName(files[0]);
        }

        fileInput.addEventListener('change', function() {
            if (this.files.length > 0) {
                updateFileName(this.files[0]);
            }
        });

        function updateFileName(file) {
            const fileName = file.name;
            const fileSize = (file.size / 1024).toFixed(2);
            dropZone.querySelector('p').textContent = `Selected: ${fileName} (${fileSize} KB)`;
            dropZone.querySelector('i').className = 'fas fa-check-circle fa-3x mb-3';
            dropZone.style.borderColor = '#26de81';
        }
    }

    // Code editor syntax highlighting (basic)
    const codeEditors = document.querySelectorAll('.code-editor');
    codeEditors.forEach(editor => {
        editor.addEventListener('keydown', function(e) {
            if (e.key === 'Tab') {
                e.preventDefault();
                const start = this.selectionStart;
                const end = this.selectionEnd;
                this.value = this.value.substring(0, start) + '    ' + this.value.substring(end);
                this.selectionStart = this.selectionEnd = start + 4;
            }
        });

        // Line numbers
        editor.addEventListener('input', updateLineNumbers);
        editor.addEventListener('scroll', syncScroll);
    });

    function updateLineNumbers() {
        // Placeholder for line numbers functionality
    }

    function syncScroll() {
        // Placeholder for scroll sync
    }

    // Threshold slider
    const thresholdRange = document.getElementById('thresholdRange');
    const thresholdValue = document.getElementById('thresholdValue');
    
    if (thresholdRange && thresholdValue) {
        thresholdRange.addEventListener('input', function() {
            const value = Math.round(this.value * 100);
            thresholdValue.textContent = value + '%';
            
            // Change color based on threshold
            if (value >= 80) {
                thresholdValue.style.background = 'linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%)';
                thresholdValue.style.color = '#ffffff';
            } else if (value >= 50) {
                thresholdValue.style.background = 'linear-gradient(135deg, #ffd700 0%, #ffaa00 100%)';
                thresholdValue.style.color = '#2d3436';
            } else {
                thresholdValue.style.background = 'linear-gradient(135deg, #26de81 0%, #20bf6b 100%)';
                thresholdValue.style.color = '#ffffff';
            }
        });
    }

    // Submission preview
    const submissionSelects = document.querySelectorAll('.submission-select');
    submissionSelects.forEach(select => {
        select.addEventListener('change', function() {
            const previewId = this.id === 'sourceSubmission' ? 'sourcePreview' : 'targetPreview';
            const preview = document.getElementById(previewId);
            
            if (this.value) {
                // Fetch submission details via AJAX
                fetchSubmissionPreview(this.value, preview);
            } else {
                preview.innerHTML = '<p class="text-muted text-center">Select a file to preview</p>';
            }
        });
    });

    function fetchSubmissionPreview(submissionId, previewElement) {
        // Show loading
        previewElement.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin fa-2x"></i><p>Loading...</p></div>';
        
        // Simulated preview (in production, this would be an AJAX call)
        setTimeout(() => {
            previewElement.innerHTML = `
                <div class="preview-content">
                    <h6><i class="fas fa-file-code"></i> Code Preview</h6>
                    <pre style="background: #2d3436; color: #26de81; padding: 1rem; border-radius: 5px; max-height: 200px; overflow-y: auto;">
# Sample code preview
def example_function():
    print("This is a preview")
    return True
                    </pre>
                </div>
            `;
        }, 500);
    }

    // Smooth scroll for anchors
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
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

    // Animate statistics on scroll
    const statCards = document.querySelectorAll('.stat-card, .score-card, .admin-stat-card');
    
    const observerOptions = {
        threshold: 0.5,
        rootMargin: '0px 0px -100px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animation = 'slideUp 0.6s ease';
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    statCards.forEach(card => observer.observe(card));

    // Confirm delete actions
    const deleteButtons = document.querySelectorAll('[data-confirm-delete]');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });

    // Auto-refresh for processing comparisons
    const processingContainer = document.querySelector('.processing-container');
    if (processingContainer) {
        let refreshCount = 0;
        const maxRefresh = 60; // Maximum 60 refreshes (5 minutes if every 5 seconds)
        
        const autoRefresh = setInterval(() => {
            refreshCount++;
            if (refreshCount >= maxRefresh) {
                clearInterval(autoRefresh);
                alert('Processing is taking longer than expected. Please check back later.');
                return;
            }
            location.reload();
        }, 5000); // Refresh every 5 seconds
    }

    // Copy code to clipboard
    const copyButtons = document.querySelectorAll('.copy-code-btn');
    copyButtons.forEach(button => {
        button.addEventListener('click', function() {
            const codeBlock = this.parentElement.querySelector('code');
            const textArea = document.createElement('textarea');
            textArea.value = codeBlock.textContent;
            document.body.appendChild(textArea);
            textArea.select();
            document.execCommand('copy');
            document.body.removeChild(textArea);
            
            // Show feedback
            this.innerHTML = '<i class="fas fa-check"></i> Copied!';
            setTimeout(() => {
                this.innerHTML = '<i class="fas fa-copy"></i> Copy';
            }, 2000);
        });
    });

    // Form validation
    const forms = document.querySelectorAll('form[data-validate]');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    field.style.borderColor = '#ff6b6b';
                    
                    // Add error message
                    if (!field.nextElementSibling || !field.nextElementSibling.classList.contains('error-message')) {
                        const errorMsg = document.createElement('small');
                        errorMsg.className = 'error-message text-danger';
                        errorMsg.textContent = 'This field is required';
                        field.parentNode.insertBefore(errorMsg, field.nextSibling);
                    }
                } else {
                    field.style.borderColor = '#26de81';
                    const errorMsg = field.nextElementSibling;
                    if (errorMsg && errorMsg.classList.contains('error-message')) {
                        errorMsg.remove();
                    }
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                alert('Please fill in all required fields');
            }
        });
    });

    // Real-time search for submissions
    const searchInput = document.getElementById('searchSubmissions');
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            const items = document.querySelectorAll('.submission-item, .comparison-item');
            
            items.forEach(item => {
                const text = item.textContent.toLowerCase();
                if (text.includes(searchTerm)) {
                    item.style.display = '';
                } else {
                    item.style.display = 'none';
                }
            });
        });
    }

    // Toggle dark mode for code previews
    const darkModeToggle = document.getElementById('darkModeToggle');
    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', function() {
            const codePreviews = document.querySelectorAll('.code-preview');
            codePreviews.forEach(preview => {
                preview.classList.toggle('light-mode');
            });
        });
    }

    // Chart animations (if charts are present)
    animateCharts();

    // Initialize tooltips
    const tooltips = document.querySelectorAll('[data-bs-toggle="tooltip"]');
    tooltips.forEach(tooltip => {
        new bootstrap.Tooltip(tooltip);
    });

    // Initialize popovers
    const popovers = document.querySelectorAll('[data-bs-toggle="popover"]');
    popovers.forEach(popover => {
        new bootstrap.Popover(popover);
    });
});

// Chart animation function
function animateCharts() {
    const gaugeFills = document.querySelectorAll('.gauge-fill');
    gaugeFills.forEach(fill => {
        const targetWidth = fill.style.width;
        fill.style.width = '0%';
        setTimeout(() => {
            fill.style.transition = 'width 1.5s ease-out';
            fill.style.width = targetWidth;
        }, 300);
    });
}

// Export data functions
function exportToCSV(tableId, filename) {
    const table = document.getElementById(tableId);
    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    rows.forEach(row => {
        const cols = row.querySelectorAll('td, th');
        const csvRow = [];
        cols.forEach(col => {
            csvRow.push(col.textContent);
        });
        csv.push(csvRow.join(','));
    });
    
    downloadCSV(csv.join('\n'), filename);
}

function downloadCSV(csv, filename) {
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.setAttribute('hidden', '');
    a.setAttribute('href', url);
    a.setAttribute('download', filename);
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
}

// Print functionality
function printReport() {
    window.print();
}

// Share functionality
function shareResult(url) {
    if (navigator.share) {
        navigator.share({
            title: 'Code Similarity Result',
            text: 'Check out this code similarity analysis',
            url: url
        }).catch(err => console.log('Error sharing:', err));
    } else {
        // Fallback: copy to clipboard
        navigator.clipboard.writeText(url).then(() => {
            alert('Link copied to clipboard!');
        });
    }
}

// Console easter egg
console.log('%c🚀 Code Similarity Detector', 'color: #26de81; font-size: 20px; font-weight: bold;');
console.log('%cBuilt with Django & Machine Learning', 'color: #4facfe; font-size: 14px;');
console.log('%c⚠️ Unauthorized access is prohibited', 'color: #ff6b6b; font-size: 12px;');
