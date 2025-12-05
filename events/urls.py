from django.urls import path
from .views import (
    RegisterUserView,
    UserProfileView,
    EventListCreateView,
    EventDetailView,
    RSVPCreateView,
    RSVPUpdateView,
    ReviewCreateView,
    ReviewListView,
    ReviewDetailView,
)

urlpatterns = [
    # User Authentication
    path("register/", RegisterUserView.as_view(), name="register"),
    path("profile/", UserProfileView.as_view(), name="profile"),

    # Event Endpoints
    path("events/", EventListCreateView.as_view(), name="event-list"),
    path("events/<int:pk>/", EventDetailView.as_view(), name="event-detail"),

    # RSVP Endpoints
    path("events/<int:event_id>/rsvp/", RSVPCreateView.as_view(), name="rsvp-create"),
    path("events/<int:event_id>/rsvp/update/", RSVPUpdateView.as_view(), name="rsvp-update"),

    # Review Endpoints
    path("events/<int:event_id>/reviews/", ReviewListView.as_view(), name="review-list"),
    path("events/<int:event_id>/review/add/", ReviewCreateView.as_view(), name="review-add"),
    path("events/<int:event_id>/reviews/<int:review_id>/", 
         ReviewDetailView.as_view(), name="review-detail"),
]