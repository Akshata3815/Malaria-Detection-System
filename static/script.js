const data = document.getElementById("predictionData");

const confidence = Number(data.dataset.confidence);

const result = data.dataset.result;


// Progress Circle

const radius = 75;

const circumference = 2 * Math.PI * radius;

const progress = document.querySelector(".progress");

progress.style.strokeDasharray = circumference;

progress.style.strokeDashoffset = circumference;

const offset = circumference - (confidence / 100) * circumference;

setTimeout(() => {

    progress.style.strokeDashoffset = offset;

}, 400);


// Prediction History

let history = JSON.parse(localStorage.getItem("history")) || [];

history.unshift({

    date: new Date().toLocaleString(),

    prediction: result,

    confidence: confidence + "%"

});

localStorage.setItem("history", JSON.stringify(history));

const tbody = document.querySelector("#historyTable tbody");

tbody.innerHTML = "";

history.forEach(item => {

    tbody.innerHTML += `

    <tr>

        <td>${item.date}</td>

        <td>${item.prediction}</td>

        <td>${item.confidence}</td>

    </tr>

    `;

});


// Download PDF

function downloadPDF(){

    const report = document.getElementById("report");

    html2pdf().from(report).save("Malaria_Detection_Report.pdf");

}