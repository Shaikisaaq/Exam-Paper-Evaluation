let totalMarks = 0;
let usn = '';

function nextStep() {
    usn = document.getElementById('usn').value;
    if (usn) {
        document.getElementById('step1').classList.add('hidden');
        document.getElementById('step2').classList.remove('hidden');
        loadQuestions();
    } else {
        alert('Please enter USN.');
    }
}

function loadQuestions() {
    fetch('/get_questions')
        .then(response => response.json())
        .then(data => {
            const questionSelect = document.getElementById('questions');
            questionSelect.innerHTML = '';
            data.questions.forEach(question => {
                const option = document.createElement('option');
                option.value = question;
                option.textContent = question;
                questionSelect.appendChild(option);
            });
        });
}

function startCamera() {
    const constraints = {
        video: true
    };
    navigator.mediaDevices.getUserMedia(constraints)
        .then((stream) => {
            const video = document.getElementById('video');
            video.srcObject = stream;
            video.play();
            document.getElementById('cameraView').classList.remove('hidden');
        })
        .catch((err) => {
            console.error('Error accessing camera: ', err);
        });
}

function captureImage() {
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const context = canvas.getContext('2d');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    context.drawImage(video, 0, 0, canvas.width, canvas.height);
    const imageData = canvas.toDataURL('image/png');
    processImage(imageData);
}

function processImage(imageData) {
    const question = document.getElementById('questions').value;
    fetch('/process_image', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ usn, question, imageData })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('evaluationResult').textContent = `Marks for ${question}: ${data.marks}`;
        totalMarks += data.marks;
        document.getElementById('step2').classList.add('hidden');
        document.getElementById('step3').classList.remove('hidden');
    });
}

function evaluateAnotherQuestion() {
    document.getElementById('step3').classList.add('hidden');
    document.getElementById('step2').classList.remove('hidden');
}

function completeEvaluation() {
    fetch('/complete_evaluation', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ usn, totalMarks })
    })
    .then(response => response.json())
    .then(() => {
        document.getElementById('step3').classList.add('hidden');
        document.getElementById('thankYou').classList.remove('hidden');
        document.getElementById('totalScore').textContent = `Total Score: ${totalMarks}`;
    });
}

function evaluateNextStudent() {
    // Redirect to the first step where the USN can be entered
    window.location.href = '/'; // Replace with the URL for the evaluation page's initial USN entry
}

function goHome() {
    // Redirect to the home page
    window.location.href = '#step1'; // Replace with your actual home page URL
}
