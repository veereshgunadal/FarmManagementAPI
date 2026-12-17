
const FINANCIAL_YEAR_API = "/financial_year";
const CATEGORY_API = "/expense_category";
const EXPENSE_API = "/crop_expense";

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

// 3. Load expenses for selected financial year
async function loadCropExpenses() {

    const table = document.getElementById("expenseTable");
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
            `${EXPENSE_API}?financial_year_id=${financialYearId}`
        );

        if (!response.ok) throw new Error("Unable to load expenses");

        const expenses = await response.json();

        table.innerHTML = "";

        if (expenses.length === 0) {
            table.innerHTML = `
                <tr><td colspan="7" class="text-center">
                    No expenses found
                </td></tr>`;
            return;
        }

        expenses.forEach(expense => {

            const row = `
                <tr>
                    <td>${expense.crop_expense_id}</td>
                    <td>${new Date(expense.expense_date).toLocaleDateString("en-IN")}</td>
                    <td>${expense.category_name || expense.category_id}</td>
                    <td>${expense.description || "-"}</td>
                    <td>₹${Number(expense.total_amount).toLocaleString("en-IN")}</td>
                    <td>₹${Number(expense.owner_paid).toLocaleString("en-IN")}</td>
                    <td>₹${Number(expense.partner_paid).toLocaleString("en-IN")}</td>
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

// 4. Create crop expense
document.getElementById("expenseForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    const token = sessionStorage.getItem("access_token");

    const expenseData = {
        expense_date: document.getElementById("expenseDate").value,
        category_name: document.getElementById("categoryName").value,
        description: document.getElementById("description").value,
        total_amount: Number(document.getElementById("totalAmount").value),
        owner_paid: Number(document.getElementById("ownerPaid").value),
        partner_paid: Number(document.getElementById("partnerPaid").value)
    };

    console.log("Expense data:", expenseData);

    try {
        const response = await fetch(EXPENSE_API, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(expenseData)
        });

        const data = await response.json();

        console.log("POST response:", response.status, data);

        if (!response.ok) {
            alert(data.detail || "Unable to save expense");
            return;
        }

        alert("Expense saved successfully!");

        document.getElementById("expenseForm").reset();

        await loadCropExpenses();

    } catch (error) {
        console.error(error);
        alert("Server connection failed");
    }
});

// 5. Financial year change event
document.getElementById("financialYear").addEventListener(
    "change",
    loadCropExpenses
);

// 6. Initialize page
async function initializeExpensePage() {
    try {
        await loadFinancialYears();
        await loadExpenseCategories();
        await loadCropExpenses();
    } catch (error) {
        console.error("Page initialization error:", error);
    }
}

initializeExpensePage();
