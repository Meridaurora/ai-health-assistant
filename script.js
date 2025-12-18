function toggleTheme() {
  document.body.classList.toggle("dark");
}

function analyze() {
  const age = Number(document.getElementById("age").value);
  const steps = Number(document.getElementById("steps").value);
  const sleep = Number(document.getElementById("sleep").value);

  const payload = {
    age: age,
    steps: steps,
    sleep: sleep
  };

  fetch("http://127.0.0.1:8000/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(payload)
  })
    .then(response => response.json())
    .then(data => {
  document.getElementById("result").innerHTML = `
     <p><strong>Health Score:</strong> ${data.score} / 100</p>
  <p><strong>Status:</strong> ${data.status}</p>
`;
})
   .catch(error => {
      document.getElementById("result").innerHTML = "Backend error";
      console.error(error);
    });
}
