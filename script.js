async function uploadFile() {

    const fileInput = document.getElementById("fileInput");

    if (fileInput.files.length === 0) {

        alert("Please select file");
        return;
    }

    const formData = new FormData();

    formData.append("file", fileInput.files[0]);

    try {

        const response = await fetch("http://127.0.0.1:5000/upload", {

            method: "POST",
            body: formData

        });

        const data = await response.json();

        showData(data);

    }

    catch (error) {

        console.log(error);

        alert("Error uploading file");

    }

}

function showData(data) {

    document.getElementById("totalExpense").innerHTML =
        `Total Expense: ₹${data.total_expense}`;

    document.getElementById("prediction").innerHTML =
        `Predicted Next Month: ₹${data.prediction}`;

    document.getElementById("topCategory").innerHTML =
        `Top Category: ${data.top_category}`;

    const tableBody = document.getElementById("tableBody");

    tableBody.innerHTML = "";

    data.transactions.forEach(item => {

        const row = `
        
        <tr>
        
            <td>${item.date}</td>
            <td>${item.description}</td>
            <td>${item.category}</td>
            <td>₹${item.amount}</td>
            
        </tr>
        
        `;

        tableBody.innerHTML += row;

    });

}