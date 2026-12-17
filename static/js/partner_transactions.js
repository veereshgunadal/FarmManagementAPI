
const FINANCIAL_YEAR_API = "/financial_year";
const PARTNER_TRANSACTION_API = "/partner_transaction";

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

/* 2. Load expense categories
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
*/
// 3. Load expenses for selected financial year
async function loadPartnerTransactions() {

    const table = document.getElementById("partnerTransactionTable");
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
            `${PARTNER_TRANSACTION_API}?financial_year_id=${financialYearId}`
        );

        if (!response.ok) throw new Error("Unable to load expenses");

        const transactions = await response.json();

        table.innerHTML = "";

        if (transactions.length === 0) {
            table.innerHTML = `
                <tr><td colspan="7" class="text-center">
                    No expenses found
                </td></tr>`;
            return;
        }

        transactions.forEach(transaction => {

            const row = `
                <tr>
                    <td>${transactions.transaction_id}</td>
                    <td>${new Date(transaction.transaction_date).toLocaleDateString("en-IN")}</td>
                    <td>${transactions.transaction_type || "-"}</td>
                    <td>₹${Number(transactions.amount).toLocaleString("en-IN")}</td>
                    <td>₹${Number(transactions.description).toLocaleString("en-IN")}</td>
                    <td>₹${transactions.createdby}</td>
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

// 4. Create
document.getElementById("partnertransactionForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    const token = sessionStorage.getItem("access_token");

    const transactionData = {
        transaction_date: document.getElementById("transactionDate").value,
        transaction_type: document.getElementById("transactionType").value,
        description: document.getElementById("description").value,
        amount: Number(document.getElementById("amount").value),
        created_by: document.getElementById("createdBy").value
    };

    console.log("Partner Transaction data:", transactionData);

    try {
        const response = await fetch(PARTNER_TRANSACTION_API, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(transactionData)
        });

        const data = await response.json();

        console.log("POST response:", response.status, data);

        if (!response.ok) {
            alert(data.detail || "Unable to save expense");
            return;
        }

        alert("Partner Transaction saved successfully!");

        document.getElementById("partnertransactionForm").reset();

        await loadCropExpenses();

    } catch (error) {
        console.error(error);
        alert("Server connection failed");
    }
});

// 5. Financial year change event
document.getElementById("financialYear").addEventListener(
    "change",
    loadPartnerTransactions
);

// 6. Initialize page
async function initializeExpensePage() {
    try {
        await loadFinancialYears();
        await loadPartnerTransactions();
    } catch (error) {
        console.error("Page initialization error:", error);
    }
}

initializeExpensePage();
