/*
 * Dashboard API integration
 *
 * IMPORTANT:
 * Replace the two URL values below with your actual FastAPI endpoint paths.
 * Keep the response property names in renderSummary() aligned with your API.
 */

const API_CONFIG = {
    financialYearsUrl: "/financial_year", /* replace with get financial year*/
    financialSummaryUrl: (id) =>
        `/financial_year_summary?financial_year_id=${id}`   /* replace with get financial year*/
};

const yearSelect = document.getElementById("financialYearSelect");
const alertBox = document.getElementById("pageAlert");

function showAlert(message) {
    alertBox.textContent = message;
    alertBox.classList.remove("d-none");
}

function clearAlert() {
    alertBox.textContent = "";
    alertBox.classList.add("d-none");
}

function formatINR(value) {
    const amount = Number(value ?? 0);
    return new Intl.NumberFormat("en-IN", {
        style: "currency",
        currency: "INR",
        maximumFractionDigits: 2
    }).format(Number.isFinite(amount) ? amount : 0);
}

async function fetchJson(url) {
    // If your APIs require JWT, add:
    // headers: { "Authorization": `Bearer ${localStorage.getItem("access_token")}` }
    const response = await fetch(url, {
        method: "GET",
        headers: { "Accept": "application/json" }
    });

    if (!response.ok) {
        const message = await response.text();
        throw new Error(`HTTP ${response.status}: ${message || response.statusText}`);
    }

    return response.json();
}

async function loadFinancialYears() {
    if (API_CONFIG.financialYearsUrl.startsWith("/REPLACE")) {
        showAlert("Update financialYearsUrl in static/js/dashboard.js with your actual GET financial years endpoint.");
        yearSelect.innerHTML = '<option value="">Configure API endpoint</option>';
        return;
    }

    try {
        const years = await fetchJson(API_CONFIG.financialYearsUrl);
        yearSelect.innerHTML = "";

        if (!Array.isArray(years) || years.length === 0) {
            yearSelect.innerHTML = '<option value="">No financial years found</option>';
            showAlert("The financial years API returned no records.");
            return;
        }

        years.forEach((year) => {
            const option = document.createElement("option");
            option.value = year.financial_year_id;
            option.textContent = year.year_name ?? year.financial_year ?? `FY ${year.financial_year_id}`;
            yearSelect.appendChild(option);
        });

        await loadFinancialSummary(yearSelect.value);
    } catch (error) {
        showAlert(`Could not load financial years. ${error.message}`);
        yearSelect.innerHTML = '<option value="">Unable to load years</option>';
    }
}

async function loadFinancialSummary(financialYearId) {
    if (!financialYearId) return;

    if (API_CONFIG.financialSummaryUrl(financialYearId).includes("REPLACE_WITH")) {
        showAlert("Update financialSummaryUrl in static/js/dashboard.js with your actual financial summary endpoint.");
        return;
    }

    clearAlert();

    try {
        const summary = await fetchJson(API_CONFIG.financialSummaryUrl(financialYearId));
        renderSummary(summary);
    } catch (error) {
        showAlert(`Could not load financial summary. ${error.message}`);
    }
}

function renderSummary(data) {
    // These keys match the sample response shared during backend development.
    document.getElementById("totalSale").textContent = formatINR(data.total_sale);
    document.getElementById("totalExpense").textContent = formatINR(data.total_expense);
    document.getElementById("netProfit").textContent = formatINR(data.net_profit);
    document.getElementById("ownerProfit").textContent = formatINR(data.owner_profit);
    document.getElementById("partnerProfit").textContent = formatINR(data.partner_profit);
    document.getElementById("partnerNeedToPayOwner").textContent =
        formatINR(data.partner_need_to_pay_owner);
    document.getElementById("ownerNeedToPayPartner").textContent =
        formatINR(data.owner_need_to_pay_partner);
}

yearSelect.addEventListener("change", (event) => {
    loadFinancialSummary(event.target.value);
});

// Mobile sidebar
const sidebar = document.getElementById("sidebar");
const menuToggle = document.getElementById("menuToggle");
const mobileOverlay = document.getElementById("mobileOverlay");

function closeSidebar() {
    sidebar.classList.remove("open");
    mobileOverlay.classList.remove("show");
}

menuToggle.addEventListener("click", () => {
    sidebar.classList.toggle("open");
    mobileOverlay.classList.toggle("show");
});
mobileOverlay.addEventListener("click", closeSidebar);

// Placeholder navigation until the other pages are built.
/*document.querySelectorAll("[data-coming-soon]").forEach((link) => {
    link.addEventListener("click", (event) => {
        event.preventDefault();
        alert(`${link.dataset.comingSoon} page is coming next.`);
        closeSidebar();
    });
});
*/
loadFinancialYears();
