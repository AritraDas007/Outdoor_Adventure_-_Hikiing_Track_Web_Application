document.addEventListener("DOMContentLoaded", () => {
  console.log("LOADED!!!!!!!!!!!!!");

  const form = document.querySelector('form');
  // alphanumric, a-z A-Z with -
  const alphaRegex = /^[\sa-z-]+$/i;

  // whitespace, A-Z comma, dash, and dots
  const noteRegex = /^[\sa-z-,\.]+$/i;

  // any positive decimal numbers
  const numRegex = /^[^-]\d+(\.\d+)?$/;

  // any positive (OR) negative number regex
  const negNumRegex = /^[-]?\d+(\.\d+)?$/;

  // 24 HOUR TIME HH:mm
  // logic: first group checks whether it's 00:00-19:00 and checks for 20:000-23:00
  // second group checks minutes :00-:59
  const hoursRegex = /^([0-1][0-9]|2[0-3]):([0-5][0-9])$/;
  

  form.addEventListener("submit", (event) => {
    // assume the form is valid UNTIL it's not valid
    let valid = true;

    // show error message
    function showError(err, message) {
      // assign the error to message and flip the valid flag
      document.getElementById(err).innerHTML = message;
      valid = false;
    }

    // clear error message
    function clearError(err) {
      // set the error to ''
      document.getElementById(err).innerHTML = '';
    }

    // validate coordinates
    function validateCoordinates(coordinates) {

      // anything BUT 0-9, dash, comma, and dot
      const cleanRegex = /[^\-\+0-9\,\.]/g;

      // replace everything that isn't a number, dash, comma, dot, plus, minus or space
      let str = coordinates.replace(cleanRegex, '');

      // split the string into an array separating the first and second element by ,
      let arr = str.split(',');

      // if there is not 2 elements in the array (lon, lat)
      if (arr.length !== 2) {
        return false;
      }

      // convert string to float
      const lat = parseFloat(arr[0]);
      const lon = parseFloat(arr[1]);

      // debug
      console.log("coordinates: " + arr[0] + ", " + arr[1]);

      // if lat or lon is not a number
      if (isNaN(lat) || isNaN(lon)) {
        return false;
      }

      // check if latitude and longitude are within:
      // [-90 to 90], [-180 to 180]
      if (lat < -90 || lat > 90 || lon < -180 || lon > 180) {
        return false;
      }

      return true;
    }

    // trail name
    // if it is NULL or does not meet the alphanumeric regex
    const tName = document.getElementById("trailName").value.trim();
    if (tName === '' || !alphaRegex.test(tName)) {
      showError('nameError', 'Please enter a valid trail name.');
    } else {
      clearError('nameError');
    }

      // trail location
      // if it is NULL or does not meet the alphanumeric regex
    const location = document.getElementById("location").value.trim();
    if (location === '' || !alphaRegex.test(location)) {
      showError('locationError', 'Please enter a valid location.');
    } else {
      clearError('locationError');
    }

      // trail distance
      // if it is NULL or does not meet the numeric regex
    const distance = document.getElementById("distance").value.trim();
    if (distance === '' || !numRegex.test(distance)) {
      showError('distanceError', 'Please enter a valid distance.');
    } else {
      clearError('distanceError');
    }

    // trail elevation
    // if it is NULL or is less than 0
    const elevation = document.getElementById("elevation").value.trim();

    if (elevation === '' || !negNumRegex.test(elevation)) {
      showError('elevationError', 'Please enter a valid elevation gain.');
    } else {
      clearError('elevationError');
    }

    // trail difficulty
    // if it is NULL
    const difficulty = document.getElementById("difficulty").value;
    if (difficulty === '') {
      showError('difficultyError', 'Please select a difficulty level.');
    } else {
      clearError('difficultyError');
    }

    // trail type
    // if it is null
    const trailType = document.getElementById("trailType").value;
    if (trailType === '') {
      showError('trailError', 'Please select a trail type.');
    } else {
      clearError('trailError');
    }

    // trail estimated time
    const estimatedTime = document.getElementById("estimatedTime").value.trim();
    if (estimatedTime === '' || !hoursRegex.test(estimatedTime) ) {
      showError('estError', 'Please enter the estimated time using HH:mm.');
    } else {
      clearError('estError');
    }

    // trail gps
    // if it is NOT NULL (has a value) and the gps is NOT valid (see the function)
    const gps = document.getElementById("gps").value.trim();
    if (gps !== '' && !validateCoordinates(gps)) {
      showError('gpsError', 'Please enter correct GPS coordinates, e.g., [90, -180].');
    } else {
      clearError('gpsError');
    }

    // trail start end coordinates
    // if it is NOT NULL or does not meet the alphanumeric regex
    const startEnd = document.getElementById("startEnd").value.trim();
    if (startEnd !== '' && !alphaRegex.test(startEnd)) {
      showError('sError', 'Please enter valid start and end points.');
    } else {
      clearError('sError');
    }

    // trail notes
    const notes = document.getElementById("notes").value.trim();
    if (notes !== '' && !noteRegex.test(notes)) {
      showError('noteError', "These characters are not allowed.");
    } else {
      clearError('noteError');
    }

    // // const approval = document.getElementById("approvalError").value.trim();
    // // if (approval === '') {
    // //   showError('approvalError', 'Please select a valid status!');
    // // } else {
    // //   clearError('approvalError');
    // // }

    // if something is not valid, prevent form from submitting
    if (!valid) {
      event.preventDefault();
    }
  });
});
