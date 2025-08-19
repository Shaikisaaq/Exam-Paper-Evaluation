document.addEventListener('DOMContentLoaded', function() {
    const messages = [
        "You will have a great experience here 😊",
        "Thank you for choosing EvalSmart 😃",
        "Work smarter, not harder 😁",
        "It's better to save time 😄"
    ];

    const messageElement = document.querySelector('.message');
    let messageIndex = 0;

    function changeMessage() {
        messageElement.textContent = messages[messageIndex];
        messageIndex = (messageIndex + 1) % messages.length;
    }

    changeMessage(); // Show first message immediately

    setInterval(changeMessage, 2000); // Change message every 2 seconds

    // Star effect on click/tap
    document.addEventListener('click', function(e) {
        createStar(e.clientX, e.clientY);
    });

    document.addEventListener('touchend', function(e) {
        const touch = e.changedTouches[0];
        createStar(touch.clientX, touch.clientY);
    });

    function createStar(x, y) {
        const star = document.createElement('div');
        star.className = 'star';
        star.style.left = `${x - 5}px`;
        star.style.top = `${y - 5}px`;
        document.body.appendChild(star);

        const emojiBurst = document.createElement('div');
        emojiBurst.className = 'emoji-burst';
        emojiBurst.style.left = `${x - 12}px`;
        emojiBurst.style.top = `${y - 12}px`;
        emojiBurst.textContent = '🌟'; // Emoji to show on burst
        document.body.appendChild(emojiBurst);

        setTimeout(() => {
            star.remove(); // Remove the star after animation ends
            emojiBurst.remove(); // Remove the emoji burst after animation ends
        }, 1000); // Match this duration with the animation duration
    }
});

// Redirect to an empty page after 7 seconds
setTimeout(function() {
    window.location.href = '/login';
}, 7000);
