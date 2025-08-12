from django.urls import path
from consumption import views as consumption_views
from users import views as user_views
from reports import views as report_views

urlpatterns = [
    path('dashboard/', consumption_views.dashboard, name='dashboard'),
    path('users/manage/', user_views.manage_users, name='manage_users'),
    path('consumption/add/', consumption_views.add_consumption, name='add_consumption'),
    path('alerts/', report_views.alerts_view, name='alerts_view'),
    path('reports/download/', report_views.download_report, name='download_report'),
]
