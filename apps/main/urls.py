from django.urls import path, include
from . import views ,cb_view, viewsets
from rest_framework.routers import DefaultRouter

route = DefaultRouter()
route.register("apartments", viewsets.ApartmentViewSet, basename="apartments")
route.register("blocks", viewsets.ObjectViewSet, basename="blocks")
route.register("objects", viewsets.BlockViewSet, basename="objects")

urlpatterns = [
# -------------  FBV -------------- #

#     path('apartments/', views.apartments_list,),
#     path('apartment/<int:pk>/',  views.apartment_detail, name='apartment_detail'),
#     path('apartment/delete/<int:pk>/',  views.apartment_delete, name='apartment_delete'),
#     path('apartment/put/<int:pk>/',  views.apartment_put, name='apartment_put'),
#     path('apartment/create/',  views.apartment_create, name='apartments_create'),

#     path('blocks/', views.block_list,),
#     path('block/<int:pk>/',  views.block_detail, name='block_detail'),
#     path('block/delete/<int:pk>/',  views.block_delete, name='block_delete'),
#     path('block/put/<int:pk>/',  views.block_put, name='block_put'),
#     path('block/create/',  views.block_create, name='block_create'),

#     path('objects/', views.object_list,),
#     path('object/<int:pk>/',  views.object_detail, name='object_detail'),
#     path('object/delete/<int:pk>/',  views.object_delete, name='object_delete'),
#     path('object/put/<int:pk>/',  views.object_put, name='apartment_put'),
#     path('object/create/',  views.object_create, name='object_create'),

# -------------  CBV -------------- #
      
    # path('apartments/', cb_view.ApartmentListCreateView.as_view() ,),
    # path('apartment/<int:pk>/',  cb_view.ApartmentRetrieveUpdateDestroyView.as_view() ,),

    # path('blocks/', cb_view.BlockListCreateView.as_view() ,),
    # path('block/<int:pk>/',  cb_view.BlockRetrieveUpdateDestroyView.as_view() ,),

    # path('objects/', cb_view.ObjectListCreateView.as_view() ,),
    # path('object/<int:pk>/',  cb_view.ObjectRetrieveUpdateDestroyView.as_view() ,),

# -------------
    path("",include(route.urls))
]
