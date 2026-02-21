const products = [
  { id: 1, name: "School Uniform Set", category: "uniforms", price: 45.0, in_stock: true },
  { id: 2, name: "Math Workbook", category: "books", price: 12.5, in_stock: true },
  { id: 3, name: "Annual Day Ticket", category: "event_tickets", price: 20.0, in_stock: true },
];

const feeLedgers = {
  1001: { student_id: 1001, student_name: "Anaya Sharma", balance_due: 380.0 },
  1002: { student_id: 1002, student_name: "Arjun Iyer", balance_due: 150.0 },
};

const attendance = [];
const grades = [];

const json = (statusCode, payload) => ({
  statusCode,
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(payload),
});

const paymentResult = (amount, method, studentId) => ({
  payment_id: `pay_${Date.now()}`,
  status: "success",
  student_id: studentId,
  method,
  amount,
  created_at: new Date().toISOString(),
});

exports.handler = async (event) => {
  const route = `${event.httpMethod} ${event.path.replace(/\/\.netlify\/functions\/api/, "")}`;
  const body = event.body ? JSON.parse(event.body) : {};
  const studentId = Number(event.queryStringParameters?.student_id);
  const category = event.queryStringParameters?.category;

  if (route === "GET /health") return json(200, { status: "ok" });

  if (route === "GET /store/products") {
    const filtered = category ? products.filter((p) => p.category === category) : products;
    return json(200, filtered);
  }

  if (route === "POST /store/checkout") {
    const total = products
      .filter((p) => (body.product_ids || []).includes(p.id))
      .reduce((acc, p) => acc + p.price, 0);

    if (total <= 0) return json(400, { error: "No valid products selected" });

    return json(200, paymentResult(Number(total.toFixed(2)), body.payment_method, body.student_id));
  }

  if (route.startsWith("GET /fees/")) {
    const id = Number(route.split("/").pop());
    if (!feeLedgers[id]) return json(404, { error: "Student ledger not found" });
    return json(200, feeLedgers[id]);
  }

  if (route === "POST /fees/pay") {
    const ledger = feeLedgers[body.student_id];
    if (!ledger) return json(404, { error: "Student ledger not found" });
    if (body.amount <= 0) return json(400, { error: "Amount must be greater than zero" });
    if (body.amount > ledger.balance_due) return json(400, { error: "Amount exceeds due balance" });

    ledger.balance_due = Number((ledger.balance_due - body.amount).toFixed(2));
    return json(200, paymentResult(body.amount, body.payment_method, body.student_id));
  }

  if (route === "GET /admin/attendance") return json(200, attendance);
  if (route === "POST /admin/attendance") {
    attendance.push(body);
    return json(200, { saved: true, count: attendance.length });
  }

  if (route === "GET /admin/grades") {
    if (!Number.isNaN(studentId)) {
      return json(200, grades.filter((g) => g.student_id === studentId));
    }
    return json(200, grades);
  }

  if (route === "POST /admin/grades") {
    grades.push(body);
    return json(200, { saved: true, count: grades.length });
  }

  return json(404, { error: "Not found" });
};
