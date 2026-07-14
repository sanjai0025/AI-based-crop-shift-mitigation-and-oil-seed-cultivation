-- CropShift AI Platform - Database Schema
-- Run this script to initialize the database

CREATE DATABASE IF NOT EXISTS cropshift_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE cropshift_db;

-- Farmers table
CREATE TABLE IF NOT EXISTS farmers (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    phone VARCHAR(15),
    location VARCHAR(100),
    state VARCHAR(50),
    land_area DOUBLE,
    soil_type VARCHAR(50),
    primary_crop VARCHAR(50),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Government schemes table
CREATE TABLE IF NOT EXISTS government_schemes (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    full_name VARCHAR(200) NOT NULL,
    description TEXT,
    amount VARCHAR(100),
    type VARCHAR(50),
    ministry VARCHAR(100),
    eligibility TEXT,
    deadline VARCHAR(50),
    application_link VARCHAR(255),
    icon VARCHAR(10),
    active BOOLEAN DEFAULT TRUE
);

-- Crop recommendations log
CREATE TABLE IF NOT EXISTS crop_recommendations (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    farmer_id BIGINT,
    soil_type VARCHAR(50),
    rainfall DOUBLE,
    temperature DOUBLE,
    ph DOUBLE,
    water_availability VARCHAR(20),
    recommended_crop VARCHAR(50),
    score INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (farmer_id) REFERENCES farmers(id) ON DELETE SET NULL
);

-- Yield predictions log
CREATE TABLE IF NOT EXISTS yield_predictions (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    farmer_id BIGINT,
    crop VARCHAR(50),
    area DOUBLE,
    season VARCHAR(20),
    irrigation VARCHAR(30),
    predicted_yield DOUBLE,
    revenue BIGINT,
    confidence INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (farmer_id) REFERENCES farmers(id) ON DELETE SET NULL
);

-- Disease detections log
CREATE TABLE IF NOT EXISTS disease_detections (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    farmer_id BIGINT,
    disease_name VARCHAR(100),
    crop VARCHAR(50),
    severity VARCHAR(20),
    confidence DOUBLE,
    image_path VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (farmer_id) REFERENCES farmers(id) ON DELETE SET NULL
);

-- Seed data: Government Schemes
INSERT INTO government_schemes (name, full_name, description, amount, type, ministry, eligibility, deadline, application_link, icon) VALUES
('PM-KISAN', 'Pradhan Mantri Kisan Samman Nidhi',
 'Direct income support of ₹6,000 per year to all farmer families in three equal installments of ₹2,000 each.',
 '₹6,000/year', 'Direct Benefit', 'Agriculture',
 'All landholding farmer families with cultivable land', 'Ongoing', 'https://pmkisan.gov.in', '💰'),

('PMFBY', 'Pradhan Mantri Fasal Bima Yojana',
 'Comprehensive crop insurance providing financial support to farmers suffering crop loss due to unforeseen events.',
 '2% Premium (Kharif)', 'Crop Insurance', 'Agriculture',
 'All farmers growing notified crops', 'Before sowing', 'https://pmfby.gov.in', '🛡️'),

('NMOOP', 'National Mission on Oilseeds and Oil Palm',
 'Special mission to increase oilseed production. Provides subsidies on seeds, fertilizers, and equipment.',
 'Up to ₹15,000/ha', 'Subsidy', 'Agriculture',
 'Farmers cultivating oilseed crops', 'Seasonal', '#', '🌱'),

('KCC', 'Kisan Credit Card',
 'Provides farmers with timely credit for agricultural needs at subsidized interest rates of 4%.',
 'Up to ₹3 Lakh @ 4%', 'Credit', 'Finance',
 'All farmers, tenant farmers, sharecroppers', 'Ongoing', '#', '💳'),

('SMAM', 'Sub-Mission on Agricultural Mechanization',
 'Financial assistance for purchase of agricultural machinery and equipment to promote farm mechanization.',
 '40-50% Subsidy', 'Equipment Subsidy', 'Agriculture',
 'Individual farmers and FPOs', 'Ongoing', '#', '🚜'),

('PKVY', 'Paramparagat Krishi Vikas Yojana',
 'Promotes organic farming through cluster approach with financial assistance for certification and marketing.',
 '₹50,000/ha over 3 years', 'Organic Farming', 'Agriculture',
 'Farmer groups (minimum 50 farmers, 50 acres)', 'Seasonal', '#', '🌿');

-- Sample farmer (password: farmer123)
INSERT INTO farmers (name, email, password, phone, location, state, land_area, soil_type, primary_crop)
VALUES ('Demo Farmer', 'demo@cropshift.com',
        '$2a$10$N9qo8uLOickgx2ZMRZoMyeIjZAgcfl7p92ldGxad68LJZdL17lHHi',
        '9876543210', 'Coimbatore', 'Tamil Nadu', 10.5, 'sandy_loam', 'Groundnut');
