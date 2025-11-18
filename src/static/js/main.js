document.addEventListener('DOMContentLoaded', function() {
    const jobForm = document.getElementById('job-form');
    const candidateForm = document.getElementById('candidate-form');

    if (jobForm) {
        jobForm.addEventListener('submit', function(event) {
            event.preventDefault();
            // Add logic to handle job submission
            alert('Job submitted successfully!');
        });
    }

    if (candidateForm) {
        candidateForm.addEventListener('submit', function(event) {
            event.preventDefault();
            // Add logic to handle candidate application
            alert('Candidate application submitted successfully!');
        });
    }
});