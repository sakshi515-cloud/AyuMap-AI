-- ==============================================================
-- AI-Assisted and Explainable API for Intelligent Mapping of
-- NAMASTE and ICD-11 TM2 Terminologies in Indian EMR Systems
-- Database Schema for MySQL 8.x / MariaDB
-- ==============================================================

CREATE DATABASE IF NOT EXISTS `medical_terminology_db` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `medical_terminology_db`;

-- Drop tables in reverse foreign key order
DROP TABLE IF EXISTS `expert_reviews`;
DROP TABLE IF EXISTS `mapping_records`;
DROP TABLE IF EXISTS `terminology_records`;

-- 1. Master Medical Terminology Records (NAMASTE & ICD-11 TM2)
CREATE TABLE `terminology_records` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `term` VARCHAR(255) NOT NULL,
    `term_hi` VARCHAR(255) NULL,
    `term_mr` VARCHAR(255) NULL,
    `namaste_code` VARCHAR(100) NULL,
    `icd11_tm2_code` VARCHAR(100) NULL,
    `icd11_biomed_code` VARCHAR(100) NULL,
    `code` VARCHAR(150) NULL,
    `system` VARCHAR(100) DEFAULT 'NAMASTE & ICD-11 TM2',
    `category` VARCHAR(100) NOT NULL,
    `category_hi` VARCHAR(100) NULL,
    `category_mr` VARCHAR(100) NULL,
    `language` VARCHAR(20) DEFAULT 'en',
    `description` TEXT NULL,
    `description_hi` TEXT NULL,
    `description_mr` TEXT NULL,
    `synonyms` TEXT NULL,
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX `idx_term` (`term`),
    INDEX `idx_namaste_code` (`namaste_code`),
    INDEX `idx_icd11_tm2_code` (`icd11_tm2_code`),
    INDEX `idx_category` (`category`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 2. Terminology Mapping Audit Trail Records
CREATE TABLE `mapping_records` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `original_term` VARCHAR(255) NOT NULL,
    `language` VARCHAR(20) DEFAULT 'en',
    `category` VARCHAR(100) NULL,
    `user_description` TEXT NULL,
    `suggested_term_id` INT NULL,
    `confidence_score` DECIMAL(5, 4) NOT NULL DEFAULT 0.0000,
    `confidence_category` VARCHAR(50) DEFAULT 'Moderate Similarity',
    `matching_method` VARCHAR(150) DEFAULT 'TF-IDF Cosine Similarity & Cross-Lingual Match',
    `expert_review_pct` DECIMAL(5, 2) NOT NULL DEFAULT 0.00,
    `simple_explanation_en` TEXT NULL,
    `simple_explanation_hi` TEXT NULL,
    `simple_explanation_mr` TEXT NULL,
    `matching_explanation` TEXT NULL,
    `mapping_status` VARCHAR(50) NOT NULL DEFAULT 'NO_SUITABLE_MATCH',
    `review_status` VARCHAR(50) DEFAULT 'NONE',
    `alternatives_json` TEXT NULL,
    `created_date` DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX `idx_original_term` (`original_term`),
    INDEX `idx_mapping_status` (`mapping_status`),
    INDEX `idx_review_status` (`review_status`),
    INDEX `idx_created_date` (`created_date`),
    CONSTRAINT `fk_mapping_suggested_term` FOREIGN KEY (`suggested_term_id`) 
        REFERENCES `terminology_records` (`id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 3. Expert Human-in-the-Loop Clinical Reviews
CREATE TABLE `expert_reviews` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `mapping_record_id` INT NOT NULL,
    `reviewer_name` VARCHAR(100) DEFAULT 'Clinical Specialist',
    `reviewer_decision` VARCHAR(50) NOT NULL, -- 'APPROVE', 'REJECT', 'FURTHER_REVIEW'
    `reviewer_comments` TEXT NULL,
    `review_date` DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX `idx_review_decision` (`reviewer_decision`),
    INDEX `idx_review_date` (`review_date`),
    CONSTRAINT `fk_review_mapping_record` FOREIGN KEY (`mapping_record_id`) 
        REFERENCES `mapping_records` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
