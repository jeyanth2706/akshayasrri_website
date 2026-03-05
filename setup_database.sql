-- =====================================================
-- Akshayasrri Enterprises — MySQL Database Setup
-- Run this BEFORE starting the Django server
-- =====================================================

-- Create the database
CREATE DATABASE IF NOT EXISTS akshayasrri_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

-- Create a dedicated user (replace 'yourpassword' with a strong password)
CREATE USER IF NOT EXISTS 'akshayasrri_user'@'localhost'
  IDENTIFIED BY 'yourpassword';

-- Grant privileges
GRANT ALL PRIVILEGES ON akshayasrri_db.* TO 'akshayasrri_user'@'localhost';
FLUSH PRIVILEGES;

-- Verify
SHOW DATABASES LIKE 'akshayasrri_db';

-- =====================================================
-- After running this script, update settings.py:
--   'USER': 'akshayasrri_user',
--   'PASSWORD': 'yourpassword',
-- Then run:
--   python manage.py makemigrations
--   python manage.py migrate
--   python manage.py createsuperuser
--   python manage.py runserver
-- =====================================================
