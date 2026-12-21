const express = require("express");
const cors = require("cors");

require("dotenv").config();

const app = express();

app.use(
  cors({
    origin: "http://localhost:5173",
  })
);

app.use(express.json());

app.get("/", (req, res) => {
  res.send("SmartTask Backend is running");
});

app.get("/api/health", (req, res) => {
  res.status(200).json({
    status: "success",
    message: "SmartTask Backend API is working",
  });
});

const PORT = process.env.PORT || 5000;

app.listen(PORT, () => {
  console.log(
    `Server running on http://localhost:${PORT}`
  );
});