const API_BASE =
  window.location.protocol === "file:"
    ? "http://localhost:8000"
    : "/.netlify/functions/api";

async function post(path, payload) {
  const res = await fetch(`${API_BASE}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return res.json();
}

document.getElementById("attendance-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const payload = {
    student_id: Number(document.getElementById("a-student-id").value),
    student_name: document.getElementById("a-student-name").value,
    day: document.getElementById("a-day").value,
    status: document.getElementById("a-status").value,
    note: document.getElementById("a-note").value,
  };
  const result = await post("/admin/attendance", payload);
  document.getElementById("attendance-output").textContent = JSON.stringify(result, null, 2);
});

document.getElementById("grade-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const payload = {
    student_id: Number(document.getElementById("g-student-id").value),
    student_name: document.getElementById("g-student-name").value,
    subject: document.getElementById("g-subject").value,
    exam: document.getElementById("g-exam").value,
    score: Number(document.getElementById("g-score").value),
  };
  const result = await post("/admin/grades", payload);
  document.getElementById("grade-output").textContent = JSON.stringify(result, null, 2);
});
