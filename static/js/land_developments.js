const FINANCIAL_YEAR_API = "/financial_year";
const CATEGORY_API = "/expense_category";
const LAND_DEVELOPMENT_API = "/land_development";

// 1. Load financial years
async function loadFinancialYears() {

    const dropdown = document.getElementById("financialYear");

    const response = await fetch(FINANCIAL_YEAR_API);
    if (!response.ok) throw new Error("Unable to load financial years");

    const years = await response.json();

    dropdown.innerHTML = '<option value="">Select Financial Year</option>';

    years.forEach(year => {
        const option = document.createElement("option");
        option.value = year.financial_year_id;
        option.textContent = year.year_name;
        dropdown.appendChild(option);
    });
}

// 2. Load expense categories
async function loadExpenseCategories() {

    const dropdown = document.getElementById("categoryName");

    const response = await fetch(CATEGORY_API);
    if (!response.ok) throw new Error("Unable to load categories");

    const categories = await response.json();

    dropdown.innerHTML = '<option value="">Select Category</option>';

    categories.forEach(category => {
        const option = document.createElement("option");

        option.value = category.category_name;  // why not id means we chagne logic, u know for only, we consider category_name inserted data,
        option.textContent = category.category_name;

        dropdown.appendChild(option);
    });
}

// 3. Load land developments for selected financial year
async function loadLandDevelopments() {

    const table = document.getElementById("landdevelopmentTable");
    const financialYearId = document.getElementById("financialYear").value;

    if (!financialYearId) {
        table.innerHTML = `
            <tr><td colspan="7" class="text-center">
                Please select financial year
            </td></tr>`;
        return;
    }

    try {
        table.innerHTML = `
            <tr><td colspan="7" class="text-center">Loading...</td></tr>`;

        const response = await fetch(
            `${LAND_DEVELOPMENT_API}?financial_year_id=${financialYearId}`
        );

        if (!response.ok) throw new Error("Unable to load land developments");

        const landdevelopments = await response.json();

        table.innerHTML = "";

        if (landdevelopments.length === 0) {
            table.innerHTML = `
                <tr><td colspan="7" class="text-center">
                    No land developments found
                </td></tr>`;
            return;
        }

        landdevelopments.forEach(landdevelopment => {

            const row = `
                <tr>
                    <td>${landdevelopment.land_development_id}</td>
                    <td>${landdevelopment.category_name || landdevelopment.category_id}</td>
                    <td>${new Date(landdevelopment.expense_date).toLocaleDateString("en-IN")}</td>
                    <td>${landdevelopment.description || "-"}</td>
                    <td>₹${Number(landdevelopment.amount).toLocaleString("en-IN")}</td>
                </tr>`;

            table.innerHTML += row;
        });

    } catch (error) {
        console.error(error);
        table.innerHTML = `
            <tr><td colspan="7" class="text-center text-danger">
                Unable to load expenses
            </td></tr>`;
    }
}

// 4. Create land development
document.getElementById("landdevelopmentForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    const token = sessionStorage.getItem("access_token");

    const landdevelopmentData = {
        category_name: document.getElementById("categoryName").value,
        expense_date: document.getElementById("expenseDate").value,
        description: document.getElementById("description").value,
        amount: Number(document.getElementById("Amount").value)
    };

    console.log("Land Development data:", landdevelopmentData);

    try {
        const response = await fetch(LAND_DEVELOPMENT_API, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(landdevelopmentData)
        });

        const data = await response.json();

        console.log("POST response:", response.status, data);

        if (!response.ok) {
            alert(data.detail || "Unable to save expense");
            return;
        }

        alert("Land Development saved successfully!");

        document.getElementById("landdevelopmentForm").reset();

        await loadLandDevelopments();

    } catch (error) {
        console.error(error);
        alert("Server connection failed");
    }
});

// 5. Financial year change event
document.getElementById("financialYear").addEventListener(
    "change",
    loadLandDevelopments
);

// 6. Initialize page
async function initializeExpensePage() {
    try {
        await loadFinancialYears();
        await loadExpenseCategories();
        await loadLandDevelopments();
    } catch (error) {
        console.error("Page initialization error:", error);
    }
}

initializeExpensePage();
