/* ==========================================================================
   MeridianRisk — Progressive Enhancement UI Controls
   No prediction calculations or sensitive data handling occurs client-side.
   ========================================================================== */

(function () {
    "use strict";

    const form = document.getElementById("risk-search-form");
    const input = document.getElementById("customer-id-input");
    const clearBtn = document.getElementById("clear-input-btn");
    const submitBtn = document.getElementById("submit-btn");
    const inlineError = document.getElementById("search-inline-error");
    const loadingPanel = document.getElementById("loading-panel");
    const resultsRegion = document.getElementById("results-region");
    const copyRefBtn = document.getElementById("copy-ref-btn");

    function updateClearVisibility() {
        if (!clearBtn || !input) return;
        clearBtn.hidden = input.value.length === 0;
    }

    function showInlineError(message) {
        if (!inlineError || !input) return;
        inlineError.textContent = message;
        inlineError.hidden = false;
        input.classList.add("input-invalid");
        input.setAttribute("aria-invalid", "true");
    }

    function clearInlineError() {
        if (!inlineError || !input) return;
        inlineError.textContent = "";
        inlineError.hidden = true;
        input.classList.remove("input-invalid");
        input.removeAttribute("aria-invalid");
    }

    function setLoadingState(isLoading) {
        if (submitBtn) {
            const btnContent = submitBtn.querySelector(".btn-content");
            const btnLoading = submitBtn.querySelector(".btn-loading");
            submitBtn.disabled = isLoading;
            if (btnContent) btnContent.hidden = isLoading;
            if (btnLoading) btnLoading.hidden = !isLoading;
        }
        if (input) {
            input.readOnly = isLoading;
        }
        if (clearBtn && isLoading) {
            clearBtn.hidden = true;
        } else if (!isLoading) {
            updateClearVisibility();
        }
        if (loadingPanel) {
            loadingPanel.hidden = !isLoading;
        }
        if (resultsRegion) {
            resultsRegion.style.display = isLoading ? "none" : "";
        }
    }

    if (input) {
        updateClearVisibility();

        input.addEventListener("input", function () {
            updateClearVisibility();
            if (inlineError && !inlineError.hidden) {
                clearInlineError();
            }
        });
    }

    if (clearBtn && input) {
        clearBtn.addEventListener("click", function () {
            input.value = "";
            clearInlineError();
            updateClearVisibility();
            input.focus();
        });
    }

    if (form && input) {
        form.addEventListener("submit", function (event) {
            const trimmed = input.value.trim();

            if (!trimmed) {
                event.preventDefault();
                showInlineError("Please enter a Customer ID to run a credit risk assessment.");
                input.focus();
                return;
            }

            if (!/^\d+$/.test(trimmed)) {
                event.preventDefault();
                showInlineError("Customer IDs must contain digits only. Check the reference and try again.");
                input.focus();
                return;
            }

            input.value = trimmed;
            clearInlineError();
            setLoadingState(true);
        });
    }

    // Reset loading state if user navigates back via browser bfcache
    window.addEventListener("pageshow", function (event) {
        if (event.persisted) {
            setLoadingState(false);
        }
    });

    // Copy Customer Reference button
    if (copyRefBtn) {
        copyRefBtn.addEventListener("click", async function () {
            const value = copyRefBtn.getAttribute("data-copy") || "";
            const label = copyRefBtn.querySelector(".copy-label");
            if (!value) return;

            try {
                if (navigator.clipboard && window.isSecureContext) {
                    await navigator.clipboard.writeText(value);
                } else {
                    const temp = document.createElement("textarea");
                    temp.value = value;
                    temp.style.position = "fixed";
                    temp.style.opacity = "0";
                    document.body.appendChild(temp);
                    temp.select();
                    document.execCommand("copy");
                    document.body.removeChild(temp);
                }
                copyRefBtn.classList.add("copied");
                if (label) label.textContent = "Copied";
                window.setTimeout(function () {
                    copyRefBtn.classList.remove("copied");
                    if (label) label.textContent = "Copy";
                }, 1800);
            } catch (_err) {
                if (label) label.textContent = "Failed";
                window.setTimeout(function () {
                    if (label) label.textContent = "Copy";
                }, 1800);
            }
        });
    }
})();
