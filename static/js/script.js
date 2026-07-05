// ===================================
// FORM VALIDATION + LOADING
// ===================================

const form = document.querySelector("form");

const predictBtn = document.getElementById("predictBtn");

const spinner = document.getElementById("loadingSpinner");

form.addEventListener("submit", function (event) {
  // HTML5 validation

  if (!form.checkValidity()) {
    event.preventDefault();

    form.reportValidity();

    return;
  }

  // Show loading spinner

  spinner.style.display = "block";

  // Disable button

  predictBtn.disabled = true;

  predictBtn.innerHTML =
    '<i class="fa-solid fa-spinner fa-spin me-2"></i>Predicting...';
});

const date = new Date(document.getElementById("selectedDate").value);

document.getElementById("day").value = date.getDate();
document.getElementById("month").value = date.getMonth() + 1;
document.getElementById("year").value = date.getFullYear();

const resetBtn = document.querySelector(".reset-btn");

resetBtn.addEventListener("click", function () {
  spinner.style.display = "none";

  predictBtn.disabled = false;

  predictBtn.innerHTML =
    '<i class="fa-solid fa-bicycle me-2"></i>Predict Bike Rentals';
});
