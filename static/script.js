document.addEventListener("DOMContentLoaded", function () {

    const gender = document.getElementById("gender");
    const pregnancies = document.getElementById("pregnancies");
    const form = document.querySelector("form");

    const loading = document.getElementById("loadingContainer");
    const button = document.getElementById("predictBtn");

    // ==========================
    // Gender Logic
    // ==========================

const pregnancyBox = document.getElementById("pregnancyBox");

function updatePregnancyField() {

    if (gender.value === "Male") {

        pregnancies.value = 0;

        pregnancies.required = false;

        pregnancyBox.style.maxHeight = "0";
        pregnancyBox.style.opacity = "0";
        pregnancyBox.style.overflow = "hidden";
        pregnancyBox.style.margin = "0";

    } else {

        pregnancies.required = true;

        pregnancyBox.style.maxHeight = "200px";
        pregnancyBox.style.opacity = "1";
        pregnancyBox.style.overflow = "visible";
        pregnancyBox.style.marginBottom = "20px";

    }

}

gender.addEventListener("change", updatePregnancyField);

updatePregnancyField();
    // ==========================
    // Form Validation
    // ==========================

    form.addEventListener("submit", function (e) {

        const age = Number(document.getElementsByName("Age")[0].value);
        const glucose = Number(document.getElementsByName("Glucose")[0].value);
        const bp = Number(document.getElementsByName("BloodPressure")[0].value);
        const bmi = Number(document.getElementsByName("BMI")[0].value);
        const insulin = Number(document.getElementsByName("Insulin")[0].value);

        if (age < 1 || age > 120) {

            alert("Age must be between 1 and 120.");
            e.preventDefault();
            return;

        }

        if (glucose < 0 || glucose > 300) {

            alert("Glucose must be between 0 and 300.");
            e.preventDefault();
            return;

        }

        if (bp < 40 || bp > 200) {

            alert("Blood Pressure must be between 40 and 200.");
            e.preventDefault();
            return;

        }

        if (bmi < 10 || bmi > 70) {

            alert("BMI must be between 10 and 70.");
            e.preventDefault();
            return;

        }

        if (insulin < 0 || insulin > 900) {

            alert("Insulin must be between 0 and 900.");
            e.preventDefault();
            return;

        }

        // ==========================
        // Loading Animation
        // ==========================

        e.preventDefault();

        button.disabled = true;

        button.innerHTML =
            '<i class="fa-solid fa-spinner fa-spin"></i> Analyzing...';

        loading.style.display = "block";

        setTimeout(function () {

            form.submit();

        }, 2000);

    });

});