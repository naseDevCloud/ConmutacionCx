document.addEventListener('DOMContentLoaded', () => {
    const track = document.querySelector('.slider-track');
    const slides = document.querySelectorAll('.slide');
    const prevBtn = document.querySelector('.prev-btn');
    const nextBtn = document.querySelector('.next-btn');
    const indicators = document.querySelectorAll('.indicator');
    
    let currentIndex = 0;
    const totalSlides = slides.length;

    // Actualiza la posición del slider
    const updateSlider = () => {
        track.style.transform = `translateX(-${currentIndex * 100}%)`;
        
        // Actualiza indicadores
        indicators.forEach((ind, index) => {
            ind.classList.toggle('active', index === currentIndex);
        });
    };

    // Eventos para botones
    nextBtn.addEventListener('click', () => {
        currentIndex = (currentIndex + 1) % totalSlides;
        updateSlider();
    });

    prevBtn.addEventListener('click', () => {
        currentIndex = (currentIndex - 1 + totalSlides) % totalSlides;
        updateSlider();
    });

    // Eventos para indicadores
    indicators.forEach(indicator => {
        indicator.addEventListener('click', () => {
            currentIndex = parseInt(indicator.dataset.slide);
            updateSlider();
        });
    });


});

