from django.urls import path
from . import views

urlpatterns = [
        path("", views.blog_index, name="blog_index"),
        path("post/<int:pk>/", views.blog_article, name="blog_article"),
        path("category/<category>/", views.blog_category, name="blog_category"),
        path("addblog/",views.blog_post, name = "blog_post")
]
 