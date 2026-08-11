from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import RegisterView,LoginView,BookViewSet,OrderListCreateView,OrderDetailView,OrderStatusView
router=DefaultRouter(); router.register("books",BookViewSet,basename="books")
urlpatterns=[path("register",RegisterView.as_view()),path("login",LoginView.as_view()),
path("orders",OrderListCreateView.as_view()),path("orders/<int:pk>",OrderDetailView.as_view()),path("orders/<int:pk>/status",OrderStatusView.as_view()),path("",include(router.urls))]
