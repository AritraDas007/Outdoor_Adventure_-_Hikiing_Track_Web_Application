function checkForm(event) {
    // Clear previous error messages
    document.getElementById("trailNameError").textContent = "";
    document.getElementById("locationFilterError").textContent = "";
    document.getElementById("difficultyFilterError").textContent = "";
    document.getElementById("minDistanceError").textContent = "";
    document.getElementById("maxDistanceError").textContent = "";
    document.getElementById("trailTypeFilterError").textContent = "";

    // Get form values
    const trailName = document.getElementById("trailName").value.trim();
    const locationFilter = document.getElementById("locationFilter").value.trim();
    const difficultyFilter = document.getElementById("difficultyFilter").value;
    const minDistanceInput = document.getElementById("minDistance").value.trim();
    const maxDistanceInput = document.getElementById("maxDistance").value.trim();
    const trailTypeFilter = document.getElementById("trailTypeFilter").value;

    let isValid = true;

    // Trail Name
    if (!trailName) {
        document.getElementById("trailNameError").textContent = "*Trail name is required.";
        isValid = false;
    } else if (!/^[a-zA-Z0-9\s-]*$/.test(trailName)) {
        document.getElementById("trailNameError").textContent = "*Trail name can only contain alphanumeric characters, spaces, and hyphens.";
        isValid = false;
    }

    // Location Filter
    if (!locationFilter) {
        document.getElementById("locationFilterError").textContent = "*Location is required.";
        isValid = false;
    } else if (!/^[a-zA-Z0-9\s-]*$/.test(locationFilter)) {
        document.getElementById("locationFilterError").textContent = "*Location can only contain alphanumeric characters, spaces, and hyphens.";
        isValid = false;
    }

    // Difficulty Filter
    if (!difficultyFilter) {
        document.getElementById("difficultyFilterError").textContent = "*Difficulty Level is required.";
        isValid = false;
    }

    // Minimum Distance
    if (!minDistanceInput) {
        document.getElementById("minDistanceError").textContent = "*Minimum Distance is required.";
        isValid = false;
    } else if (isNaN(minDistanceInput) || parseFloat(minDistanceInput) < 0) {
        document.getElementById("minDistanceError").textContent = "*Minimum Distance must be a valid number.";
        isValid = false;
    }

    // Maximum Distance
    if (!maxDistanceInput) {
        document.getElementById("maxDistanceError").textContent = "*Maximum Distance is required.";
        isValid = false;
    } else if (isNaN(maxDistanceInput) || parseFloat(maxDistanceInput) < 0) {
        document.getElementById("maxDistanceError").textContent = "*Maximum Distance must be a valid number.";
        isValid = false;
    }

    // Trail Type Filter
    if (!trailTypeFilter) {
        document.getElementById("trailTypeFilterError").textContent = "*Trail Type is required.";
        isValid = false;
    }

    // Prevent form from submitting if invalid
    if (!isValid) {
        event.preventDefault();
    }

    // Allow form to submit if valid
    return isValid;
}

// Add event listener to form
document.getElementById("trailSearch").addEventListener("submit", function (event) {
    checkForm(event);
});
