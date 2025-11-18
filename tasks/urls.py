from django.urls import path
from tasks.views import ( 
    Dashboard,
    Force_bio
    

)

urlpatterns = [
    # -----------------------------
    # Manager & User Dashboards
    # -----------------------------
    path('manager-dashboard/', Dashboard, name='manager-dashboard'),
    # path('user-dashboard/', user_dashboard, name='user-dashboard'),

    # -----------------------------
    # Force Bio 
    # -----------------------------
    path('bio/', Force_bio, name='force-bio')
    # -----------------------------
    # Company Views
    # -----------------------------
    

    # Optional old path


    # -----------------------------
    # Member Posting View
    # -----------------------------
    # path('member-posting/', member_posting_view, name='member-posting'), 

    # ..................................
    # ALL Company history..............
   


]
