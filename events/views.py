from rest_framework import generics, permissions, filters, status
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from .models import Event, RSVP, Review, UserProfile
from .serializers import (
    EventSerializer,
    RSVPSerializer,
    ReviewSerializer,
    RegisterSerializer,
    UserProfileSerializer
)
from .permissions import IsOrganizerOrReadOnly
from django.contrib.auth.models import User
from django.db.models import Q
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied


# Register
class RegisterUserView(generics.CreateAPIView):
    serializer_class = RegisterSerializer


# Profile View / Update
class UserProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return UserProfile.objects.get(user=self.request.user)


# Event List + Create with Search and Filter
class EventListCreateView(generics.ListCreateAPIView):
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['location', 'organizer']
    search_fields = ['title', 'description', 'location']
    ordering_fields = ['start_time', 'created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        user = self.request.user
        
        # For authenticated users, show public events + their private events
        if user.is_authenticated:
            return Event.objects.filter(
                Q(is_public=True) | 
                Q(organizer=user) |
                Q(rsvps__user=user)
            ).distinct()
        
        # For anonymous users, only show public events
        return Event.objects.filter(is_public=True)

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)


# Event Detail (Retrieve, Update, Delete)
class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = EventSerializer
    permission_classes = [IsOrganizerOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        
        if user.is_authenticated:
            queryset = Event.objects.filter(
                Q(is_public=True) | 
                Q(organizer=user) |
                Q(rsvps__user=user)
            ).distinct()
        else:
            queryset = Event.objects.filter(is_public=True)
        
        return queryset

    def get_object(self):
        queryset = self.filter_queryset(self.get_queryset())
        
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        filter_kwargs = {self.lookup_field: self.kwargs[lookup_url_kwarg]}
        
        try:
            obj = queryset.get(**filter_kwargs)
        except Event.DoesNotExist:
            raise PermissionDenied(
                "You don't have permission to access this event or it doesn't exist."
            )
        
        self.check_object_permissions(self.request, obj)
        return obj


# RSVP Create
class RSVPCreateView(generics.CreateAPIView):
    serializer_class = RSVPSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        event = get_object_or_404(Event, id=self.kwargs['event_id'])
        
        # Check if user already RSVPed to this event
        if RSVP.objects.filter(event=event, user=self.request.user).exists():
            raise PermissionDenied("You have already RSVPed to this event.")
        
        serializer.save(event=event, user=self.request.user)


# RSVP Update
class RSVPUpdateView(generics.UpdateAPIView):
    serializer_class = RSVPSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return get_object_or_404(
            RSVP,
            event_id=self.kwargs['event_id'],
            user=self.request.user
        )


# Review Create
class ReviewCreateView(generics.CreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        event = get_object_or_404(Event, id=self.kwargs['event_id'])
        
        if Review.objects.filter(event=event, user=self.request.user).exists():
            raise PermissionDenied("You have already reviewed this event.")
        
        serializer.save(event=event, user=self.request.user)


# Review List
class ReviewListView(generics.ListAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return Review.objects.filter(event_id=self.kwargs['event_id'])


# Review Update/Delete
class ReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Users can only access their own reviews
        return Review.objects.filter(user=self.request.user)

    def get_object(self):
        # Get review for specific event
        return get_object_or_404(
            Review,
            event_id=self.kwargs['event_id'],
            id=self.kwargs['review_id'],
            user=self.request.user  # ← Only user's own reviews
        )