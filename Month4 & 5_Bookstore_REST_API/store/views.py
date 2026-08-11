from django.contrib.auth.models import User
from django.db.models import Q
from rest_framework import generics, permissions, status, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Book,Order
from .serializers import RegisterSerializer,BookSerializer,OrderSerializer,CreateOrderSerializer
from .permissions import IsAdminRole

class RegisterView(generics.CreateAPIView):
    queryset=User.objects.all(); serializer_class=RegisterSerializer; permission_classes=[permissions.AllowAny]
class LoginView(APIView):
    permission_classes=[permissions.AllowAny]
    def post(self,request):
        from django.contrib.auth import authenticate
        user=authenticate(username=request.data.get("username"),password=request.data.get("password"))
        if not user:return Response({"error":"Invalid credentials"},status=401)
        r=RefreshToken.for_user(user); return Response({"refresh":str(r),"access":str(r.access_token),"role":"Admin" if user.is_staff else "Customer"})
class BookViewSet(viewsets.ModelViewSet):
    queryset=Book.objects.all().order_by("-id"); serializer_class=BookSerializer
    def get_permissions(self):
        if self.action in ["create","update","partial_update","destroy"]: return [IsAdminRole()]
        return [permissions.IsAuthenticated()]
    def get_queryset(self):
        qs=super().get_queryset()
        search=self.request.query_params.get("search")
        if search: qs=qs.filter(Q(title__icontains=search)|Q(authors__icontains=search)|Q(genre__icontains=search))
        return qs
class OrderListCreateView(generics.ListCreateAPIView):
    serializer_class=OrderSerializer
    def get_queryset(self):
        return Order.objects.all().order_by("-created_at") if self.request.user.is_staff else Order.objects.filter(user=self.request.user).order_by("-created_at")
    def create(self,request,*args,**kwargs):
        s=CreateOrderSerializer(data=request.data,context={"request":request}); s.is_valid(raise_exception=True); o=s.save()
        return Response(OrderSerializer(o).data,status=201)
class OrderDetailView(generics.RetrieveAPIView):
    queryset=Order.objects.all(); serializer_class=OrderSerializer
    def get_queryset(self): return super().get_queryset() if self.request.user.is_staff else super().get_queryset().filter(user=self.request.user)
class OrderStatusView(APIView):
    permission_classes=[IsAdminRole]
    def put(self,request,pk):
        o=Order.objects.get(pk=pk); status_value=request.data.get("status")
        if status_value not in dict(Order.STATUS): return Response({"error":"Invalid status"},status=400)
        o.status=status_value; o.save(); return Response(OrderSerializer(o).data)
