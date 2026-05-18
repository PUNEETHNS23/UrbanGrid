// All Libraries
require("dotenv").config();
const express = require("express");
const connectDBs = require("./config/db");
const dotenv = require("dotenv");
const cors = require("cors");
const cookieParser = require("cookie-parser");

// Import Routes
const userRoutes = require("./routes/user");
const propertyRoutes = require("./routes/property");
const demandRoutes = require("./routes/demand");
const authRoutes = require("./routes/auth");

// Configs
dotenv.config();
connectDBs();

const app = express();

//Middlewares
app.use(express.urlencoded({ extended: true }));
app.use(express.json());
app.use(cookieParser());
app.use(cors({
  origin: process.env.FRONTEND_URL || 'http://localhost:3000',
  credentials: true,
}));

// Routes
app.use("/api/auth", authRoutes);
app.use('/api/users', userRoutes);
app.use('/api/properties', propertyRoutes);
app.use('/api/demands', demandRoutes);


// Server
const PORT = process.env.PORT || 5000;
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));