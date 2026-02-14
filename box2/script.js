const images = [
    'images/1.jpg',
    'images/2.jpg',
    'images/3.jpg',
    'images/4.jpg',
    'images/5.jpg'
];

const sliderImage = document.getElementById('slider_pictures');
const prevBtn = document.getElementById('previous-btn');
const nextBtn = document.getElementById('next-btn');
const currentImageSpan = document.getElementById('present_pictures');
const totalImagesSpan = document.getElementById('all_pictures');

let currentIndex = 0;

totalImagesSpan.textContent = images.length;

function updateImage() {
    sliderImage.src = images[currentIndex];
    sliderImage.alt = `Что-то пошло не так. Тут должно было появиться Фото № ${currentIndex + 1}.`;
    currentImageSpan.textContent = currentIndex + 1;
}

nextBtn.addEventListener('click', () => {
    currentIndex++;
    if (currentIndex >= images.length) {
        currentIndex = 0; 
    }
    updateImage();
});

prevBtn.addEventListener('click', () => {
    currentIndex--;
    if (currentIndex < 0) {
        currentIndex = images.length - 1;
    }
    updateImage();
});

updateImage();

document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') {
        prevBtn.click();
    } else if (e.key === 'ArrowRight') {
        nextBtn.click();
    }
});