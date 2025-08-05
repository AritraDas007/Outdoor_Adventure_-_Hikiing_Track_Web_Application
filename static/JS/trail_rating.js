document.addEventListener("DOMContentLoaded", function () {
  const form = document.querySelector("form");
  const trailName = document.getElementById("trailName");
  const rating = document.getElementById("rating");
  const comment = document.getElementById("comment");

  form.addEventListener("submit", function (event) {
    let isValid = true;
    let messages = [];

    // Validate Trail Name (Required)
    if (trailName.value.trim() === "") {
      document.getElementById("trailName-error").innerText = "Trail Name is required.";
      isValid = false;
    }

    // Validate Rating (Required & Range 1-5)
    if (rating.value === "" || !["1", "2", "3", "4", "5"].includes(rating.value)) {
      document.getElementById("rating-error").innerText = "Please select a rating from 1 to 5.";;
      isValid = false;
    }

    // Optional: Validate Review Comment Length (optional field)
    if (comment.value.length > 500) {
      document.getElementById("comment-limit").innerText = "please write down your comment within 500 words."
      isValid = false;
    }

    // If not valid, prevent submission and show alert
    if (!isValid) {
      event.preventDefault();
    }
  });
});


  
  