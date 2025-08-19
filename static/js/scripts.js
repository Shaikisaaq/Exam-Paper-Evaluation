$(document).ready(function () {
    let numImages = 0;
    let imagesCaptured = 0;
    let imagesData = [];
    let marksData = [];
    let captureMode = '';
    let cameraStream;

    // Handle form submission to get number of images and capture/upload mode
    $('#submitNumImages').click(function () {
        numImages = parseInt($('#num_images').val());
        captureMode = $('#capture_option').val();

        if (!numImages || !captureMode) {
            alert('Please fill out all fields.');
            return;
        }

        generateImageSections(numImages, captureMode);
    });

    // Generate sections for capturing or uploading images
    function generateImageSections(count, mode) {
        $('#imageSections').empty();

        for (let i = 1; i <= count; i++) {
            $('#imageSections').append(`
                <div class="image-section" id="section_${i}">
                    <p>Question ${i}</p>
                    ${mode === 'capture' ? `<button class="openCamera" data-section="${i}">Capture Image ${i}</button>` : `<input type="file" class="uploadImage" data-section="${i}">`}
                    <div id="preview_${i}" class="image-preview"></div>
                </div>
            `);
        }

        if (mode === 'capture') {
            setupCameraCapture();
        } else {
            setupImageUpload();
        }
    }

    // Setup camera capture functionality
    function setupCameraCapture() {
        $('.openCamera').click(function () {
            const sectionId = $(this).data('section');
            $('#cameraContainer').show();
            $('#captureNow').data('section', sectionId);
            startCamera();
        });

        $('#captureNow').click(function () {
            const sectionId = $(this).data('section');
            const context = $('#canvas')[0].getContext('2d');
            context.drawImage($('#video')[0], 0, 0, 640, 480);
            const imageData = $('#canvas')[0].toDataURL('image/png');
            imagesData[sectionId - 1] = imageData;
            showPreview(sectionId, imageData);

            // Ask for marks after capturing the image
            const marks = prompt(`Enter marks for Question ${sectionId}:`);
            marksData[sectionId - 1] = marks;

            $('#cameraContainer').hide();
            stopCamera();

            imagesCaptured++;

            if (imagesCaptured === numImages) {
                $('#nextButton').show();
            }
        });
    }

    // Start the camera stream
    function startCamera() {
        navigator.mediaDevices.getUserMedia({ video: true }).then((stream) => {
            cameraStream = stream;
            $('#video')[0].srcObject = stream;
        }).catch((err) => {
            console.error('Error accessing the camera:', err);
        });
    }

    // Stop the camera stream
    function stopCamera() {
        if (cameraStream) {
            cameraStream.getTracks().forEach(track => track.stop());
        }
    }

    // Setup image upload functionality
    function setupImageUpload() {
        $('.uploadImage').change(function (event) {
            const sectionId = $(this).data('section');
            const file = event.target.files[0];
            const reader = new FileReader();

            reader.onload = function (e) {
                const imageData = e.target.result;
                imagesData[sectionId - 1] = imageData;
                showPreview(sectionId, imageData);

                // Ask for marks after uploading the image
                const marks = prompt(`Enter marks for Question ${sectionId}:`);
                marksData[sectionId - 1] = marks;

                imagesCaptured++;

                if (imagesCaptured === numImages) {
                    $('#nextButton').show();
                }
            };

            reader.readAsDataURL(file);
        });
    }

    // Display the captured or uploaded image as a preview
    function showPreview(sectionId, imageData) {
        $(`#preview_${sectionId}`).html(`<img src="${imageData}" width="200">`);
    }

    // Handle the final submission of all images and marks
    $('#nextButton').click(function () {
        const requestData = {
            images: imagesData,
            descriptions: marksData
        };

        $('#loadingAnimation').show();

        // Make an AJAX request to submit the images and marks
        $.ajax({
            url: captureMode === 'capture' ? '/upload_images' : '/upload_from_storage',
            type: 'POST',
            contentType: 'application/json',
            data: JSON.stringify(requestData),
            success: function (response) {
                alert('Images and marks uploaded successfully!');
                $('#loadingAnimation').hide();
                // Redirect or take further action as needed
                window.location.href = '/page2';
            },
            error: function (err) {
                console.error('Error uploading data:', err);
                $('#loadingAnimation').hide();
            }
        });
    });
});