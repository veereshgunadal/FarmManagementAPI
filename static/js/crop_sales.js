
const FINANCIAL_YEAR_API = "/financial_year"; // Change if your actual GET URL differs
const CROP_SALES_API = "/crop_sale";

async function loadFinancialYears() {

    const dropdown = document.getElementById("financialYear");

    const response = await fetch(FINANCIAL_YEAR_API);

    if (!response.ok) {
        throw new Error("Unable to load financial years");
    }

    const years = await response.json();

    dropdown.innerHTML = '<option value="">Select Financial Year</option>';

    years.forEach(year => {
        const option = document.createElement("option");

        option.value = year.financial_year_id;
        option.textContent = year.year_name;

        dropdown.appendChild(option);
    });
}

async function loadCropSales() {

    const table = document.getElementById("cropSalesTable");
    const financialYearId = document.getElementById("financialYear").value;

    if (!financialYearId) {
        table.innerHTML = `
            <tr><td colspan="6" class="text-center">
                Please select a financial year
            </td></tr>`;
        return;
    }

    try {
        table.innerHTML = `
            <tr><td colspan="6" class="text-center">Loading...</td></tr>`;

        const response = await fetch(
            `${CROP_SALES_API}?financial_year_id=${financialYearId}`
        );

        if (!response.ok) {
            throw new Error("Failed to load crop sales");
        }

        const sales = await response.json();

        table.innerHTML = "";

        if (sales.length === 0) {
            table.innerHTML = `
                <tr><td colspan="6" class="text-center">
                    No crop sales found
                </td></tr>`;
            return;
        }

        sales.forEach(sale => {
            const row = `
                <tr>
                    <td>${sale.crop_sale_id}</td>
                    <td>${new Date(sale.sale_date).toLocaleDateString("en-IN")}</td>
                    <td>${sale.crop_name}</td>
                    <td>${sale.quantity} ${sale.unit}</td>
                    <td>₹${Number(sale.total_amount).toLocaleString("en-IN")}</td>
                    <td>${sale.description || "-"}</td>
                </tr>`;

            table.innerHTML += row;
        });

    } catch (error) {
        console.error(error);

        table.innerHTML = `
            <tr><td colspan="6" class="text-center text-danger">
                Unable to load crop sales
            </td></tr>`;
    }
}

document.getElementById("financialYear").addEventListener(
    "change",
    loadCropSales
);

async function initializeCropSalesPage() {
    try {
        await loadFinancialYears();
        await loadCropSales();
    } catch (error) {
        console.error(error);

        document.getElementById("cropSalesTable").innerHTML = `
            <tr><td colspan="6" class="text-center text-danger">
                Unable to initialize Crop Sales page
            </td></tr>`;
    }
}

initializeCropSalesPage();

document.getElementById("cropSaleForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    const saleData = {
        crop_name: document.getElementById("cropName").value,
        sale_date: document.getElementById("saleDate").value,
        quantity: Number(document.getElementById("quantity").value),
        unit: document.getElementById("unit").value,
        total_amount: Number(document.getElementById("totalAmount").value),
        description: document.getElementById("description").value
    };

    // console.log("Sale data:", saleData); - print request body in browser console

    const token = sessionStorage.getItem("access_token");
    console.log("Token:", token);

    const response = await fetch("/crop_sale", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify(saleData)
    });

    if (!response.ok) {
        alert("Unable to save crop sale");
        return;
    }

    alert("Crop sale saved successfully!");

    document.getElementById("cropSaleForm").reset();

    await loadFinancialYears();
    await loadCropSales();
});
