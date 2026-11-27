
document.addEventListener("DOMContentLoaded", function () {
    console.log("InsureConnect dashboard loaded.");

    // Keep text search and category filtering in sync.
    const searchInput = document.getElementById("insuranceSearch");
    const categorySelect = document.getElementById("insuranceCategory");

    if (searchInput) {
        searchInput.addEventListener("input", applyInsuranceFilters);
    }

    if (categorySelect) {
        categorySelect.addEventListener("change", applyInsuranceFilters);
    }
});


// ==========================================
// INSURANCE SEARCH + CATEGORY FILTER
// ==========================================

function applyInsuranceFilters() {
    const searchInput = document.getElementById("insuranceSearch");
    const categorySelect = document.getElementById("insuranceCategory");

    const searchText = searchInput
        ? searchInput.value.trim().toLowerCase()
        : "";

    const selectedCategory = categorySelect
        ? categorySelect.value
        : "all";

    const cards = document.querySelectorAll(".category-card");
    let visibleCount = 0;

    cards.forEach(function (card) {
        const category = (card.dataset.category || "").toLowerCase();
        const title = card.querySelector("h3")?.textContent.toLowerCase() || "";
        const description = card.querySelector("p")?.textContent.toLowerCase() || "";

        const matchesSearch =
            !searchText ||
            category.includes(searchText) ||
            title.includes(searchText) ||
            description.includes(searchText);

        const matchesCategory =
            selectedCategory === "all" ||
            category === selectedCategory;

        const visible = matchesSearch && matchesCategory;

        card.hidden = !visible;

        if (visible) visibleCount++;
    });

    const results = document.getElementById("insuranceSearchResults");

    if (results) {
        results.textContent = visibleCount === 0
            ? "No matching insurance categories found."
            : `${visibleCount} insurance categor${visibleCount === 1 ? "y" : "ies"} found.`;
    }
}

// Preserve the names used by the existing HTML.
function searchInsurance() {
    applyInsuranceFilters();
}

function filterInsurance() {
    applyInsuranceFilters();
}

function findInsurance() {
    applyInsuranceFilters();

    const section = document.getElementById("schemes");

    if (section) {
        section.scrollIntoView({ behavior: "smooth", block: "start" });
    }
}


// ==========================================
// PAGE NAVIGATION
// These paths must match Django urls.py.
// ==========================================

function navigateTo(path) {
    if (typeof path === "string" && path.startsWith("/")) {
        window.location.assign(path);
    }
}

function openProfile() {
    navigateTo("/profile/");
}

function openLearning() {
    navigateTo("/learn/");
}

function viewAllUpdates() {
    navigateTo("/updates/");
}

function openCategory(category) {
    const allowedCategories = [
        "health",
        "life",
        "vehicle",
        "agriculture",
        "property",
        "travel"
    ];

    if (!allowedCategories.includes(category)) {
        console.error("Unknown insurance category:", category);
        return;
    }

    navigateTo("/insurance/" + category + "/");
}


// ==========================================
// OFFICIAL SOURCES
// Verify URLs before publishing.
// ==========================================

function openSource(source) {
    const sources = {
        government: "https://www.india.gov.in/",
        regulator: "https://irdai.gov.in/",
        documents: "https://irdai.gov.in/"
    };

    const url = sources[source];

    if (!url) {
        console.error("Unknown official source:", source);
        return;
    }

    window.open(url, "_blank", "noopener,noreferrer");
}


// ==========================================
// FRAUD AWARENESS
// ==========================================

function openFraudAwareness() {
    const section = document.getElementById("fraud");

    if (section) {
        section.scrollIntoView({ behavior: "smooth", block: "start" });
    } else {
        navigateTo("/fraud-awareness/");
    }
}


// ==========================================
// LOGOUT
// Requires a Django logout form with CSRF token.
// ==========================================

function logoutUser() {
    const confirmed = window.confirm("Are you sure you want to log out?");

    if (!confirmed) return;

    const logoutForm = document.getElementById("logout-form");

    if (logoutForm) {
        logoutForm.requestSubmit();
        return;
    }

    // Do not issue a GET request to log out.
    // Add the CSRF-protected POST form in the template.
    console.error(
        "Logout form not found. Add a CSRF-protected Django logout form."
    );
}
