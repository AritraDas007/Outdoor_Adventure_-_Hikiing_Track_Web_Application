from django.urls import path
from trail_pages import views

urlpatterns = [
    path("", views.home, name="home"),
    path('Trails/kentlyn/', views.kentlyn, name='kentlyn'),
    path('Trails/grand_canyon/', views.grand_canyon, name='grand_canyon'),
    path('Trails/locklyes/', views.locklyes, name='locklyes'),
    path('Trails/bouddi/', views.bouddi, name='bouddi'),
    path('Trails/tommos/', views.tommos, name='tommos'),
    path('Trails/plateau/', views.plateau, name='plateau'),
    path('Trails/northern_rivers/', views.northern_rivers, name='northern_rivers'),
    path('Trails/burramoko/', views.burramoko, name='burramoko'),
    path('search/', views.trail_search, name='trail_search'),
    path('trail/<int:id>/', views.trail_detail, name='trail_detail'),
    path('search-by-name/', views.search_by_name, name='search_by_name'),
    path('filter/', views.trail_search_filtering, name='filter'),
    path('submit-trail/', views.trail_submission, name='trail_submission'),

]
