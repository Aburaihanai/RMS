// Custom carousel functionality
document.addEventListener('DOMContentLoaded', function() {
    const heroCarousel = document.getElementById('heroCarousel');
    
    if (heroCarousel) {
        // Auto-advance carousel
        const carousel = new bootstrap.Carousel(heroCarousel, {
            interval: 5000,
            pause: 'hover',
            wrap: true
        });
        
        // Pause carousel on hover
        heroCarousel.addEventListener('mouseenter', function() {
            carousel.pause();
        });
        
        heroCarousel.addEventListener('mouseleave', function() {
            carousel.cycle();
        });
    }
});