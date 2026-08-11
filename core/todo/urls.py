from django.urls import path , include
from .views import * 


app_name = 'todo'


urlpatterns = [
    path ('api/',  include('todo.api.v1.urls')), 
    path ("index/" , indexView , name = 'index'),
    path ("logout/" , logoutView , name = 'logout'),
    
    
]
