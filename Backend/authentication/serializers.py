from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.db import transaction
from .models import Donor, Receiver
from rest_framework_simplejwt.tokens import RefreshToken


User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)
    blood_group = serializers.CharField(required=True)
    address = serializers.CharField(required=True)
    latitude = serializers.FloatField(required=True)
    longitude = serializers.FloatField(required=True)
    travel_radius = serializers.IntegerField(required=False)

    class Meta:
        model = User

        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "phone_number",
            "aadhar_number",
            "role",
            "password",
            "confirm_password",

            "blood_group",
            "address",
            "latitude",
            "longitude",
            "travel_radius",
        ]

        extra_kwargs = {
            "password": {"write_only": True}
        }

    def validate(self, attrs):
        if attrs["password"] != attrs["confirm_password"]:
            raise serializers.ValidationError(
                {"confirm_password": "Passwords do not match."}
            )
        if User.objects.filter(username=attrs["username"]).exists():
            raise serializers.ValidationError(
                {"username": "Username already exists."}
            )
        if User.objects.filter(email=attrs["email"]).exists():
            raise serializers.ValidationError(
                {"email": "Email already exists."}
            )
        if User.objects.filter(phone_number=attrs["phone_number"]).exists():
            raise serializers.ValidationError(
                {"phone_number": "Phone number already exists."}
            )
        if len(attrs["aadhar_number"]) != 12:
            raise serializers.ValidationError(
                {"aadhar_number": "Aadhar number must be 12 digits."}
            )
        if attrs["role"] == "DONOR":
            if "travel_radius" not in attrs:
                raise serializers.ValidationError(
                    {"travel_radius": "Travel radius is required for donors."}
                )
        return attrs

    @transaction.atomic
    def create(self, validated_data):
        confirm_password = validated_data.pop("confirm_password")
        blood_group = validated_data.pop("blood_group")
        address = validated_data.pop("address")
        latitude = validated_data.pop("latitude")
        longitude = validated_data.pop("longitude")
        travel_radius = validated_data.pop("travel_radius", None)
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()

        if user.role == "DONOR":
            Donor.objects.create(
                user=user,
                blood_group=blood_group,
                address=address,
                latitude=latitude,
                longitude=longitude,
                travel_radius=travel_radius,
                availability=True,
            )

        elif user.role == "RECEIVER":
            Receiver.objects.create(
                user=user,
                blood_group=blood_group,
                address=address,
                latitude=latitude,
                longitude=longitude,
            )
        return user



class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()
    def save(self):
        token = RefreshToken(self.validated_data["refresh"])
        token.blacklist()