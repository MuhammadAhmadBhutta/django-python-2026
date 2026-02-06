# CourseWithBhuttag

## Project Overview
CourseWithBhuttag is a Django-based web application designed to manage and display courses. It provides a user-friendly interface for browsing courses, viewing details, and interacting with course-related content.

## Features
- **Course Management**: Add, edit, and delete courses.
- **Dynamic Pages**: Templates for pages like About, Blogs, Course Details, Index, and Login.
- **Admin Interface**: Manage courses and other data through Django's admin panel.
- **Static and Media Files**: Includes CSS for styling and placeholders for static and user-uploaded images.

## Project Structure
```
coursewithbhuttag/
    __init__.py
    asgi.py
    settings.py
    urls.py
    views.py
    wsgi.py

courses/
    __init__.py
    admin.py
    apps.py
    models.py
    tests.py
    urls.py
    views.py
    migrations/

static/
    css/
        style.css
    images/

media/
    images/

templates/
    about.html
    blogs.html
    course_detail.html
    index.html
    login.html

db.sqlite3
manage.py
```

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd coursewithbhuttag
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Apply migrations:
   ```bash
   python manage.py migrate
   ```
5. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Usage
- Access the application at `http://127.0.0.1:8000/`.
- Use the admin interface at `http://127.0.0.1:8000/admin/`.

## Contributing
1. Fork the repository.
2. Create a new branch:
   ```bash
   git checkout -b feature-branch
   ```
3. Commit your changes:
   ```bash
   git commit -m "Add new feature"
   ```
4. Push to the branch:
   ```bash
   git push origin feature-branch
   ```
5. Open a pull request.

## License
This project is licensed under the MIT License.

## Additional Details

### Technologies Used
- **Backend**: Django (Python)
- **Frontend**: HTML, CSS
- **Database**: SQLite
- **Version Control**: Git

### Key Files and Directories
- **`coursewithbhuttag/settings.py`**: Contains project settings, including database configuration and installed apps.
- **`coursewithbhuttag/urls.py`**: Defines the URL patterns for the project.
- **`courses/models.py`**: Defines the database schema for courses.
- **`courses/views.py`**: Contains the logic for rendering course-related pages.
- **`templates/`**: Stores HTML templates for the frontend.
- **`static/`**: Contains static files like CSS and images.
- **`media/`**: Stores user-uploaded files.

### Future Enhancements
- **User Authentication**: Add user registration and login functionality.
- **Search Functionality**: Implement a search bar to find courses easily.
- **Responsive Design**: Optimize the application for mobile devices.
- **API Integration**: Provide RESTful APIs for external integrations.

### Contact
For any queries or support, please contact:
- **Email**: support@coursewithbhuttag.com
- **GitHub Issues**: Open an issue in the repository.

# Subscribe & like

If you found this project helpful, please consider subscribing to my channel and liking the repository!

### watch the more videos on data science & AI

[CODE WITH BHUTTA G](https://www.youtube.com/@CODEWITHBHUTTAG)