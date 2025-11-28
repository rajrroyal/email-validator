document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("validateForm");
  if (!form) return;

  const emailInput = document.getElementById("emailInput");
  const validateBtn = document.getElementById("validateBtn");
  const validateBtnText = document.getElementById("validateBtnText");
  const validateBtnSpinner = document.getElementById("validateBtnSpinner");
  const errorAlert = document.getElementById("errorAlert");
  const resultCard = document.getElementById("resultCard");
  const resultHeader = document.getElementById("resultHeader");
  const resultBody = document.getElementById("resultBody");
  const remainingCount = document.getElementById("remainingCount");
  const validateUrl = form.dataset.validateUrl;

  form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const email = emailInput.value.trim();
    if (!email) {
      errorAlert.textContent = "Please enter an email address.";
      errorAlert.classList.remove("d-none");
      resultCard.classList.add("d-none");
      return;
    }

    validateBtn.disabled = true;
    validateBtnText.classList.add("d-none");
    validateBtnSpinner.classList.remove("d-none");
    errorAlert.classList.add("d-none");
    resultCard.classList.add("d-none");

    try {
      const csrfToken = document.querySelector("[name=csrfmiddlewaretoken]").value;
      const response = await fetch(validateUrl, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": csrfToken,
        },
        body: JSON.stringify({ email }),
      });

      const data = await response.json();

      if (response.ok && data.success) {
        const result = data.result;
        if (typeof data.remaining === "number") {
          remainingCount.textContent = data.remaining;
        }

        const badgeClass =
          result.final_status === "valid"
            ? "success"
            : result.final_status === "risky"
            ? "warning"
            : "danger";

        resultHeader.textContent = `Result for ${email}`;
        resultBody.innerHTML = `
          <p><strong>Final status:</strong> <span class="badge bg-${badgeClass}">${result.final_status}</span></p>
          <p><strong>Deliverability score:</strong> ${result.deliverability_score}/100</p>
          <p><strong>Syntax valid:</strong> ${result.syntax_valid ? "✓ Yes" : "✗ No"}</p>
          <p><strong>MX records found:</strong> ${
            result.mx_records && result.mx_records.length > 0
              ? result.mx_records.join(", ")
              : "None"
          }</p>
          <p><strong>SMTP connect:</strong> ${
            result.smtp_connect ? "✓ Yes" : "✗ No"
          }</p>
          <p><strong>Inbox exists:</strong> ${
            result.inbox_exists ? "✓ Yes" : "✗ No"
          }</p>
          <p><strong>Catch-all detected:</strong> ${
            result.catch_all_detected ? "⚠ Yes" : "No"
          }</p>
          <p><strong>Disposable domain:</strong> ${
            result.disposable ? "⚠ Yes" : "No"
          }</p>
          <p><strong>Domain age:</strong> ${result.domain_age_days} days</p>
        `;
        resultCard.classList.remove("d-none");
      } else {
        errorAlert.textContent =
          data.error || "Validation failed. Please try again.";
        errorAlert.classList.remove("d-none");
        if (typeof data.remaining === "number") {
          remainingCount.textContent = data.remaining;
        }
      }
    } catch (err) {
      errorAlert.textContent =
        "Network error. Please check your connection and try again.";
      errorAlert.classList.remove("d-none");
    } finally {
      validateBtn.disabled = false;
      validateBtnText.classList.remove("d-none");
      validateBtnSpinner.classList.add("d-none");
    }
  });
});


