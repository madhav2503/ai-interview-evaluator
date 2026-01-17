let currentQuestionId = null;

function startInterview() {
  const round = document.getElementById("round").value;

  if (!round) {
    alert("Please select an interview round");
    return;
  }

  fetch("http://127.0.0.1:5000/random-question", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ round: round })
  })
  .then(res => res.json())
  .then(data => {
    currentQuestionId = data.id;

    document.getElementById("questionText").innerText = data.question;
    document.getElementById("questionBox").classList.remove("hidden");

    // Reset UI
    document.getElementById("answer").value = "";
    document.getElementById("result").classList.add("hidden");

    // Reset circular progress
    const circle = document.getElementById("progressCircle");
    const radius = 60;
    const circumference = 2 * Math.PI * radius;
    circle.style.strokeDashoffset = circumference;
  })
  .catch(err => {
    console.error(err);
    alert("Failed to load question");
  });
}

function evaluateAnswer() {
  if (currentQuestionId === null) {
    alert("Please start the interview first");
    return;
  }

  const answer = document.getElementById("answer").value;

  if (!answer.trim()) {
    alert("Please enter your answer");
    return;
  }

  const circle = document.getElementById("progressCircle");
  const radius = 60;
  const circumference = 2 * Math.PI * radius;

  fetch("http://127.0.0.1:5000/evaluate", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      question_id: currentQuestionId,
      answer: answer
    })
  })
  .then(res => res.json())
  .then(data => {
    const score = data.final_score;

    // Update score
    document.getElementById("finalScore").innerText = score;

    // Animate circular progress
    const offset = circumference - (score / 100) * circumference;
    circle.style.strokeDashoffset = offset;

    // Color logic
    if (score >= 80) {
      circle.style.stroke = "#00c853";
    } else if (score >= 60) {
      circle.style.stroke = "#ffb300";
    } else {
      circle.style.stroke = "#d50000";
    }

    // Show result
    document.getElementById("result").classList.remove("hidden");

    // Breakdown
    document.getElementById("semantic").innerText = data.breakdown.semantic;
    document.getElementById("keyword").innerText = data.breakdown.keyword;
    document.getElementById("length").innerText = data.breakdown.length;
    document.getElementById("grammar").innerText = data.breakdown.grammar;

    // Explanation AI
    document.getElementById("explanationText").innerText = data.explanation;
  })
  .catch(err => {
    alert("Error connecting to backend");
    console.error(err);
  });
}

