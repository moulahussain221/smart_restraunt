// Smart Restaurant - Custom JavaScript

document.addEventListener('DOMContentLoaded', function() {
    
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Search functionality
    const searchInput = document.querySelector('input[name="search"]');
    if (searchInput) {
        searchInput.addEventListener('keyup', function(e) {
            if (e.key === 'Enter') {
                this.form.submit();
            }
        });
    }

    // Cart quantity update
    const quantityInputs = document.querySelectorAll('input[type="number"][name="quantity"]');
    quantityInputs.forEach(function(input) {
        input.addEventListener('change', function() {
            const form = this.closest('form');
            if (form) {
                form.submit();
            }
        });
    });

    // Confirm before logout
    const logoutLinks = document.querySelectorAll('a[href*="logout"]');
    logoutLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            // Only prevent default if it's a link (not a form button)
            if (this.tagName === 'A') {
                // Let Django handle logout redirect
            }
        });
    });

    // Table selection highlight
    const tableCards = document.querySelectorAll('.form-check.card');
    tableCards.forEach(function(card) {
        const radio = card.querySelector('input[type="radio"]');
        if (radio) {
            radio.addEventListener('change', function() {
                tableCards.forEach(function(c) {
                    c.classList.remove('border-warning');
                    c.style.backgroundColor = '';
                });
                if (this.checked) {
                    card.classList.add('border-warning');
                    card.style.backgroundColor = '#fff9e6';
                }
            });
        }
    });

    // Mobile menu close on link click
    const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    
    navLinks.forEach(function(link) {
        link.addEventListener('click', function() {
            if (navbarCollapse.classList.contains('show')) {
                const bsCollapse = new bootstrap.Collapse(navbarCollapse);
                bsCollapse.hide();
            }
        });
    });

    // Form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });

    // Order status polling (for user to see real-time status)
    const orderStatusElements = document.querySelectorAll('[data-order-id]');
    if (orderStatusElements.length > 0) {
        // Poll every 30 seconds for order status updates
        setInterval(function() {
            orderStatusElements.forEach(function(element) {
                const orderId = element.dataset.orderId;
                fetch(`/api/order-status/${orderId}/`)
                    .then(response => response.json())
                    .then(data => {
                        if (data.status) {
                            const statusBadge = element.querySelector('.badge');
                            if (statusBadge) {
                                statusBadge.textContent = data.status;
                                statusBadge.className = 'badge ' + data.badge_class;
                            }
                        }
                    })
                    .catch(error => console.error('Error checking order status:', error));
            });
        }, 30000);
    }

    // Image lazy loading
    const images = document.querySelectorAll('img[data-src]');
    const imageObserver = new IntersectionObserver(function(entries, observer) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.removeAttribute('data-src');
                observer.unobserve(img);
            }
        });
    });

    images.forEach(function(img) {
        imageObserver.observe(img);
    });

    // Quantity increment/decrement buttons
    const quantityButtons = document.querySelectorAll('.qty-btn');
    quantityButtons.forEach(function(btn) {
        btn.addEventListener('click', function() {
            const input = this.parentElement.querySelector('input');
            let value = parseInt(input.value);
            if (this.classList.contains('qty-minus')) {
                value = Math.max(1, value - 1);
            } else {
                value = Math.min(10, value + 1);
            }
            input.value = value;
            input.dispatchEvent(new Event('change'));
        });
    });

    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(function(anchor) {
        anchor.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href !== '#') {
                e.preventDefault();
                const target = document.querySelector(href);
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth'
                    });
                }
            }
        });
    });

    // Add to cart animation
    const addToCartButtons = document.querySelectorAll('.add-to-cart-btn');
    addToCartButtons.forEach(function(btn) {
        btn.addEventListener('click', function() {
            const icon = this.querySelector('i');
            if (icon) {
                icon.classList.remove('fa-cart-plus');
                icon.classList.add('fa-check');
                setTimeout(function() {
                    icon.classList.remove('fa-check');
                    icon.classList.add('fa-cart-plus');
                }, 2000);
            }
        });
    });

    // Date picker minimum date
    const dateInputs = document.querySelectorAll('input[type="date"]');
    dateInputs.forEach(function(input) {
        if (input.name === 'date' || input.id === 'id_date') {
            const today = new Date().toISOString().split('T')[0];
            input.setAttribute('min', today);
        }
    });

    console.log('Smart Restaurant - JavaScript initialized');
});

// Helper function to format currency
function formatCurrency(amount) {
    return '$' + parseFloat(amount).toFixed(2);
}

// Helper function to show notification
function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.setAttribute('role', 'alert');
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('main .container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        setTimeout(function() {
            alertDiv.remove();
        }, 5000);
    }
}

