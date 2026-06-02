from django.urls import path
from . import views

#performing routing
urlpatterns = [
    path('', views.login, name="login"),
     path('signup/', views.signup, name="signup"),
      path('dashboard/', views.dashboard, name="dashbard"),
      path('dashboard/doctor/', views.doctor, name="doctor"),
      path('dashboard/doctor/savedoctor/', views.save_doctor, name="save_doctor"),
      path('dashboard/doctor/update_doctor/<int:doctor_id>', views.update_doctor, name="update_doctor"),
        path('dashboard/doctor/delete_doctor/<int:doctor_id>', views.delete_doctor, name="delete_doctor"),
       path('dashboard/activedoctors/', views.activedoctors, name="activedoctors"),
        path('dashboard/inactivedoctors/', views.inactivedoctors, name="inactivedoctors"),
      path('dashboard/patient/', views.patient, name="patient"),
      path('dashboard/stuff/', views.stuff, name="stuff"),
      path('dashboard/system_users/', views.system_users, name="system_users"),
      path('dashboard/report/', views.report, name="report"),
       path('dashboard/assign_consultant/', views.assign_consultant, name="assign_consultant"),
       path('lab/', views.lab, name="lab"),
        path('dashboard/scan/', views.scan, name="scan"),
       path('password/', views.password, name="Home")
      
]