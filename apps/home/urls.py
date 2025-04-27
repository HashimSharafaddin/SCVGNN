
from django.urls import path, re_path
from apps.home import views

urlpatterns = [

    # # The home page
    path('', views.index, name = 'index'),

    # The home page
    # path('home', views.home, name='home'),

    path('scan', views.scan_page, name='scan_page'),
    path('scan_results/', views.show_scan_results, name='scan_results'),
    path('history', views.history_page, name='history_page'),
    path('search_history/', views.search_history, name='search_history'),
    path('delete_history_item/<int:item_id>/', views.delete_history_item, name='delete_history_item'),



    # Matches any html file
    re_path(r'^.*\.*', views.pages, name='pages'),

]
