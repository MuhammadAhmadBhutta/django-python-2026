from django.http import HttpResponse
from django.shortcuts import render
from courses.models import Courses
# home view
def home(request):
    courses = Courses.objects.all() #ORM
    context = {
        'courses': courses
    }
    return render(request, 'index.html', context) 

def blogs(request):
    return render(request, 'blogs.html')

def about(request):
    return render(request, 'about.html')

def login(request):
    return render(request, 'login.html')



# # blog view
# def blog(request):
#     html_content = """
#     <!DOCTYPE html>
#     <html>
#     <head>
#         <title>Blogs Page</title>
#         <style>
#             body {
#                 font-family: Arial, sans-serif;
#                 margin: 0;
#                 padding: 0;
#                 background-color: #f4f4f9;
#             }
#             .container {
#                 max-width: 800px;
#                 margin: 50px auto;
#                 padding: 20px;
#                 background: #ffffff;
#                 border-radius: 8px;
#                 box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
#             }
#             h1 {
#                 color: #333333;
#                 text-align: center;
#             }
#             p {
#                 color: #666666;
#                 line-height: 1.6;
#             }
#         </style>
#     </head>
#     <body>
#         <div class="container">
#             <h1>Welcome to the Blogs Page</h1>
#             <p>Here you will find a collection of interesting articles and posts created by BhuttaG. Stay tuned for more updates!</p>
#         </div>
#     </body>
#     </html>
#     """
#     return HttpResponse(html_content)
#     return HttpResponse("Welcome to the blogs page by BhuttaG!")