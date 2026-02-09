# Simple Contact Management Website (Django)

## 📌 Project Overview

The **Simple Contact Management Website** is a basic Django web application that allows website visitors to submit their contact details through a form. These submissions are stored in a database and can be viewed and managed by an admin through the Django admin panel.

This project is designed for beginners to understand Django fundamentals such as models, views, templates, forms, and the admin interface.

---

## 🎯 Project Goal

To build a simple Django website where:
- Users can submit contact information
- Admin can view and manage submitted data using the Django admin panel

---

## 👥 Target Users

1. **Website Visitors**
   - Submit contact details using the contact form

2. **Admin**
   - View and delete contact submissions via the Django admin panel

---

## 🛠 Technology Stack

- **Backend:** Django  
- **Database:** SQLite  
- **Frontend:** HTML, CSS, Bootstrap (optional)  
- **Version Control:** Git & GitHub  

---

## ✨ Features

- Contact form with the following fields:
  - Name
  - Email
  - Phone Number
  - Message
- Data storage using SQLite database
- Django Admin Panel:
  - View contact submissions
  - Delete contact records
- Basic pages:
  - Home Page
  - Contact Page
  - Thank You Page

---

## 🗃 Database Model (Contact)

| Field Name   | Type |
|--------------|------|
| id           | AutoField |
| name         | CharField |
| email        | EmailField |
| phone        | CharField |
| message      | TextField |
| created_at  | DateTimeField |

---

## 🔄 User Flow

Visitor opens website  
→ Navigates to Contact Page  
→ Fills contact form  
→ Submits form  
→ Data saved in database  
→ Admin views submissions in Django Admin Panel  

---

## 🚀 Getting Started Project 
Install Python and Django on the system

Step 1: Set Up Development Environment

Install Python (3.x)

Verify Python installation:

python --version


Create a virtual environment:

python -m venv venv


Activate the virtual environment:

Windows:

venv\Scripts\activate


Mac/Linux:

source venv/bin/activate


Install Django:

pip install django

Step 2: Create Django Project

Create a new Django project:

django-admin startproject cmwebsite


Move into the project directory:

cd cmwebsite


Run the development server to verify setup:

python manage.py runserver

Step 3: Create Django App

Create a new app for contact management:

python manage.py startapp contact


Register the app in settings.py:

INSTALLED_APPS = [
    'contact',
]

Step 4: Create Database Model

Define a Contact model in models.py with fields:

Name

Email

Phone number

Message

Created date

Example fields:

name = models.CharField(max_length=100)
email = models.EmailField()
phone = models.CharField(max_length=15)
message = models.TextField()
created_at = models.DateTimeField(auto_now_add=True)


Make migrations:

python manage.py makemigrations


Apply migrations:

python manage.py migrate

Step 5: Create Views and Forms

Create a contact form using Django forms

Handle form submission in views

Save submitted data to the database

Redirect user to a Thank You page after successful submission

Step 6: Create Templates and URLs

Create templates for:

Home page

Contact page

Thank You page

Configure URL patterns in:

urls.py (project and app)

Connect views to templates

Add basic styling using HTML and CSS (Bootstrap optional)

🔐 Admin Panel Setup

Register the Contact model in admin.py

Create an admin (superuser) account:

python manage.py createsuperuser


Run the development server:

python manage.py runserver


Access admin panel at:

http://127.0.0.1:8000/admin/


Admin can:

View contact submissions

Delete contact records








