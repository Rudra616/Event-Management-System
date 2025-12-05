from rest_framework.permissions import BasePermission, SAFE_METHODS
from .models import RSVP


# Only Organizer Can Edit/Delete Event
class IsOrganizer(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.organizer == request.user


# Public Event or User Must Be Invited
class IsEventPublicOrInvited(BasePermission):

    def has_permission(self, request, view):

        return True

    def has_object_permission(self, request, view, obj):
        # Allow all safe methods (GET, HEAD, OPTIONS)
        if request.method in SAFE_METHODS:
            # Public event → visible to everyone
            if obj.is_public:
                return True
            
            # Check if user is authenticated
            if not request.user.is_authenticated:
                return False
            
            # User is organizer → allow
            if obj.organizer == request.user:
                return True
            
            # Check if user has RSVP to this event
            return RSVP.objects.filter(event=obj, user=request.user).exists()
        
        # For write operations (PUT, PATCH, DELETE), 
        # we rely on IsOrganizerOrReadOnly permission
        return True


# Organizer Can Edit, Everyone Can Read
class IsOrganizerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        # Allow GET, HEAD, OPTIONS for everyone
        if request.method in SAFE_METHODS:
            return True

        # Allow edit only to organizer
        return obj.organizer == request.user