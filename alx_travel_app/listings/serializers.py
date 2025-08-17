from rest_framework import serializers
from .models import Listing, Booking, User, Location, Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ('payment_id', 'booking_id', 'amount', 'status')


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('user_id', 'first_name', 'last_name', 'email_address')


class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = '__all__'


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'


class ListingSerializer(serializers.ModelSerializer):
    bookings = BookingSerializer(many=True)
    city = serializers.CharField(source='location_id.city')
    country = serializers.CharField(source='location_id.country')
    zip_code = serializers.CharField(source='location_id.zip_code')

    class Meta:
        model = Listing
        fields = [
            'property_id',
            'host_id',
            'name',
            'city',
            'country',
            'zip_code',
            'price_per_night',
            'created_at'
        ]
