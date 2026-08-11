from django.contrib.auth.models import User
from rest_framework import generics,permissions,status,viewsets
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from django.db.models import Q
from .models import Item,Order
from .serializers import RegisterSerializer,ItemSerializer,OrderSerializer,CreateOrderSerializer
from .permissions import IsAdminRole
class RegisterView(generics.CreateAPIView): queryset=User.objects.all(); serializer_class=RegisterSerializer; permission_classes=[permissions.AllowAny]
class LoginView(APIView):
 permission_classes=[permissions.AllowAny]
 def post(self,r):
  from django.contrib.auth import authenticate
  u=authenticate(username=r.data.get('username'),password=r.data.get('password'))
  if not u:return Response({'error':'Invalid credentials'},status=401)
  t=RefreshToken.for_user(u); return Response({'refresh':str(t),'access':str(t.access_token),'role':'Admin' if u.is_staff else 'Customer'})
class ItemViewSet(viewsets.ModelViewSet):
 queryset=Item.objects.all().order_by('-id'); serializer_class=ItemSerializer
 def get_permissions(self): return [IsAdminRole()] if self.action in ['create','update','partial_update','destroy'] else [permissions.IsAuthenticated()]
 def get_queryset(self):
  q=super().get_queryset(); s=self.request.query_params.get('search'); cat=self.request.query_params.get('category'); brand=self.request.query_params.get('brand')
  if s:q=q.filter(Q(name__icontains=s)|Q(brand__icontains=s)|Q(category__icontains=s))
  if cat:q=q.filter(category__iexact=cat)
  if brand:q=q.filter(brand__iexact=brand)
  return q
class OrderListCreateView(generics.ListCreateAPIView):
 serializer_class=OrderSerializer
 def get_queryset(self): return Order.objects.all().order_by('-created_at') if self.request.user.is_staff else Order.objects.filter(user=self.request.user).order_by('-created_at')
 def create(self,r,*a,**kw):
  s=CreateOrderSerializer(data=r.data,context={'request':r}); s.is_valid(raise_exception=True); o=s.save(); return Response(OrderSerializer(o).data,status=201)
class OrderDetailView(generics.RetrieveAPIView):
 serializer_class=OrderSerializer
 def get_queryset(self): return Order.objects.all() if self.request.user.is_staff else Order.objects.filter(user=self.request.user)
class OrderStatusView(APIView):
 permission_classes=[IsAdminRole]
 def put(self,r,pk):
  o=Order.objects.get(pk=pk); v=r.data.get('status')
  if v not in dict(Order.STATUS):return Response({'error':'Invalid status'},status=400)
  o.status=v;o.save();return Response(OrderSerializer(o).data)
