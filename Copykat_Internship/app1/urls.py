from django.urls import path
from .views import *

urlpatterns = [
    path('create/',create_student,name='Create_student'),

    path('students/',get_students,name='Get_student'),

    path('order/',order_student,name='order_student'),

    path('student/<int:iu_number>/',get_student,name='filter_student'),

    path('update/<int:iu_number>/',update_student,name='update_student'),

    path('delete/<int:iu_number>/',delete_student,name='delete_student'),

    path('count/',student_count,name='count_student'),

    path('login/',login_view,name="login"),

    path('logout/',logout_view,name="logout"),

]