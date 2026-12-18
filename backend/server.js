const express = require("express"); // Import the Express library which is used to create the server and handle routing it is a web framework for Node.js
const cors = require("cors"); // Import the CORS middleware which is used to enable Cross-Origin Resource Sharing (CORS) for the server it allows the server to accept requests from different origins
require("dotenv").config(); // Import the dotenv library which is used to load environment variables from a .env file into process.env it allows you to manage configuration settings for different environments (development, production, etc.)

const app = express(); // Create an Express application

app.use(cors()); // Use the CORS middleware
app.use(express.json()); // Use the JSON parser middleware
app.use(express.json());

const PORT = process.env.PORT || 5000; // Set the port for the server to listen on, either from the environment variable or default to 5000

// Welcome route
app.get("/", (req, res) => {
    res.json({
        message: "Smart Task Manager API is running!"
    });
});

// Health check route
app.get("/api/health", (req, res) => {
    res.status(200).json({
        success: true,
        service: "Node.js Backend",
        status: "Healthy"
    });
});

// Start server
app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});
