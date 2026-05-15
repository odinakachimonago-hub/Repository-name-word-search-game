const express = require("express");
const app = express();

app.use(express.static("public"));

// 🔗 Backend API route
app.get("/api/message", (req, res) => {
  res.json({ message: "Hello from backend 🚀" });
});

app.listen(3000, () => {
  console.log("Server running on http://localhost:3000");
});
