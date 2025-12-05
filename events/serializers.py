from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, Event, RSVP, Review
from datetime import timedelta
from django.utils import timezone


# User Serializer
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]


# Register Serializer
class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            password=validated_data["password"]
        )
        UserProfile.objects.create(user=user, full_name=user.username)
        return user


# Profile Serializer
class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = UserProfile
        fields = "__all__"


# Event Serializer
class EventSerializer(serializers.ModelSerializer):
    organizer = UserSerializer(read_only=True)

    class Meta:
        model = Event
        fields = "__all__"
        extra_kwargs = {
            'location': {'required': False},
            'start_time': {'required': False},
            'end_time': {'required': False},
            'organizer': {'read_only': True},  # Make organizer read-only
        }

    def create(self, validated_data):
        now = timezone.now()
        validated_data.setdefault('location', "TBD")
        validated_data.setdefault('start_time', now)
        validated_data.setdefault('end_time', now + timedelta(hours=1))
        return super().create(validated_data)


class RSVPSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = RSVP
        fields = "__all__"
        extra_kwargs = {
            'user': {'read_only': True},
            'event': {'read_only': True},
        }
    
    def validate(self, data):
        # Check for duplicate RSVP (same user, same event)
        request = self.context.get('request')
        view = self.context.get('view')
        
        if request and hasattr(request, 'user'):
            event_id = None
            
            # Get event_id from context or instance
            if self.instance:
                event_id = self.instance.event.id
            elif view and hasattr(view, 'kwargs'):
                event_id = view.kwargs.get('event_id')
            
            if event_id:
                # Check if this user already has an RSVP for this event
                existing_rsvp = RSVP.objects.filter(
                    event_id=event_id,
                    user=request.user
                ).first()
                
                # If creating new RSVP and one already exists, raise error
                if not self.instance and existing_rsvp:
                    raise serializers.ValidationError({
                        'non_field_errors': ['You have already RSVPed to this event.']
                    })
                
                # If updating, ensure it's the user's own RSVP
                if self.instance and self.instance.user != request.user:
                    raise serializers.ValidationError({
                        'non_field_errors': ['You can only update your own RSVP.']
                    })
        
        return data
    

class ReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Review
        fields = "__all__"
        extra_kwargs = {
            'user': {'read_only': True},
            'event': {'read_only': True},
            'rating': {
                'required': True,
                'min_value': 0,
                'max_value': 5,
                'error_messages': {
                    'min_value': 'Rating must be between 0 and 5.',
                    'max_value': 'Rating must be between 0 and 5.'
                }
            },
            'comment': {
                'required': True,
                'allow_blank': False,
                'error_messages': {
                    'blank': 'Comment cannot be empty.'
                }
            }
        }

    def validate_rating(self, value):
        if value < 0 or value > 5:
            raise serializers.ValidationError("Rating must be between 0 and 5.")
        return value

    def validate(self, data):
        # Check if user already reviewed this event
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            event = self.instance.event if self.instance else None
            if not event and 'event' in self.context:
                event = self.context['event']
            
            if event and Review.objects.filter(event=event, user=request.user).exists():
                if not self.instance:  # Only for new reviews, not updates
                    raise serializers.ValidationError({
                        'non_field_errors': ['You have already reviewed this event.']
                    })
        return data