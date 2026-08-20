from django.urls import path
from teameco import views


urlpatterns = [
   path('',views.home,name='home'),
   path('about/',views.demo1,name='aboutus'), 
   path('awareness/',views.demo2,name='awareness3'),
   path('news/',views.demo3,name='news'),
   path('contact/',views.demo4,name='contact'),
   path('login/',views.demo5,name='loginpage'),
   path('signin/',views.demo6,name='signin'),
    path('navbar/',views.demo7,name='navbar'),
    path('userdash/',views.demo8,name='userdash'),
    path('navbar2/',views.demo9,name='navbar2'),
    path('myinventory/',views.demo10,name='addinventory'),
    path('myewaste/',views.demo11,name='myewaste'),
    path('sheduled/',views.demo12,name='sheduled'),
    path('recycle/',views.demo13,name='recycle'),
    path('admindash/',views.demo14,name='admindash'),
    path('navbar3/',views.demo15,name='navbar3'),
    path('adminseller/',views.demo16,name='adminseller'),
    path('collector/',views.demo17,name='collector'),
    path('navbar4/',views.demo18,name='navbar4'),
    path('buyerdash/',views.demo19,name='buyerdash'),
    path('collectoraddress/',views.demo20,name='collectoraddress'),
    path('choosecentre/',views.demo21,name='choosecentre'),
    path('mypickups/',views.demo22,name='mypickups'),
    path('homefooter/',views.demo23,name='homefooter'),
    path('contactfooter/',views.demo24,name='contactfooter'),
    path('buyerfooter/',views.demo25,name='buyerfooter'),
    path('pickupfooter/',views.demo26,name='pickupfooter'),
    path('userfooter/',views.demo27,name='userfooter'),
    path('sheduledfooter/',views.demo28,name='sheduledfooter'),
   path('recyclefooter/',views.demo29,name='recyclefooter'),
   path('editprofile/',views.demo30,name='editprofile'),
   path('editbuyer/',views.demo31,name='editbuyer'),
   path('editadmin/',views.demo32,name='editadmin'),
   path('updateadmin/<int:id>',views.updateadmin,name='updateadmin'),
   path('deleteaccount/<int:id>',views.deleteaccount,name='deleteaccount'),
   path('logoutpage/',views.logoutpage,name='logoutpage'),
    path('feedback/',views.demo33,name='feedback'),
     path('deleterecord/<int:id>',views.deleterecord,name='deleterecord'),
      path('delete/<int:id>',views.delete,name='delete'),
 

]

