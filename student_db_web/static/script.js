// 1. Handle Security Status Display
document.addEventListener("DOMContentLoaded", function() {
    const rows = document.querySelectorAll("#studentTable tbody tr");

    rows.forEach(row => {
        const statusCell = row.querySelector(".status-cell");
        const isValid = row.getAttribute("data-valid");

        if (isValid === "True") {
            statusCell.innerHTML = "✅ Verified";
            statusCell.style.color = "green";
        } else if (isValid === "New") {
            statusCell.innerHTML = "🕒 Pending";
            statusCell.style.color = "gray";
        } else {
            statusCell.innerHTML = "⚠️ TAMPERED";
            statusCell.style.color = "red";
            statusCell.parentElement.style.backgroundColor = "#ffe6e6"; // Highlight row
        }
    });
});

// 2. Live Search/Filter Function
function filterTable() {
    const input = document.getElementById("searchInput").value.toUpperCase();
    const rows = document.querySelectorAll("#studentTable tbody tr");

    rows.forEach(row => {
        const text = row.innerText.toUpperCase();
        row.style.display = text.includes(input) ? "" : "none";
    });
}